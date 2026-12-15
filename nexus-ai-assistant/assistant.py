import asyncio
import json
import logging
import time

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    INPUT_PRICE,
    MAX_TOOL_ROUNDS,
    OUTPUT_PRICE,
    TOOL_TIMEOUT,
)
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from retry_with_tool_call import metrics
from tools import TOOL_MAP, TOOLS

logger = logging.getLogger(__name__)

model = ChatGoogleGenerativeAI(model=GEMINI_MODEL, google_api_key=GEMINI_API_KEY)

model_with_tools = model.bind_tools(TOOLS)



async def execute_tool(tool_call: dict) -> ToolMessage:
    name = tool_call["name"]
    args = tool_call["args"]
    call_id = tool_call["id"]

    selected_tool = TOOL_MAP.get(name)

    if selected_tool is None:
        return ToolMessage(
            content="Error: This tool is not registered", tool_call_id=call_id
        )

    try:
        # validate model-generated arguments
        schema = selected_tool.args_schema
        validated_args = schema.model_validate(args)

        # Execute with a timeout
        result = await asyncio.wait_for(
            selected_tool.ainvoke(validated_args.model_dump()), timeout=TOOL_TIMEOUT
        )

        return ToolMessage(
            content=json.dumps(result, default=str), tool_call_id=call_id, name=name
        )

    except TimeoutError:
        metrics["tool_errors"] += 1

        logger.warning("Tool %s timed out", name)

        result = {
            "error": (
                "The tool could not complete the request. "
                "Please try again or explain the limitation."
            )
        }

        return ToolMessage(content=json.dumps(result), tool_call_id=call_id, name=name)


async def execute_tools(tool_calls: list) -> list:
    results = await asyncio.gather(*[execute_tool(call) for call in tool_calls])
    return results


async def stream_model_response(selected_model, conversation):
    full_response = None

    async for chunk in selected_model.astream(conversation):
        if full_response is None:
            full_response = chunk
        else:
            full_response += chunk

        if isinstance(chunk.content, str):
            print(chunk.content, end="", flush=True)

        elif isinstance(chunk.content, list):
            for block in chunk.content:
                if isinstance(block, dict) and block.get("type") == "text":
                    print(block.get("text", ""), end="", flush=True)
    if full_response is None:
        return None

    return AIMessage(
        content=full_response.content,
        tool_calls=full_response.tool_calls,
        usage_metadata=full_response.usage_metadata,
    )


async def run_assistant_turn(conversation: list, user_message: str):
    started_at = time.perf_counter()

    # reset per_request counters
    metrics.update({"tool_calls": 0, "retries": 0, "tool_errors": 0})

    conversation.append(HumanMessage(content=user_message))

    input_tokens = 0
    output_tokens = 0
    model_calls = 0
    needs_final_response = False

    for round_number in range(MAX_TOOL_ROUNDS):
        model_calls += 1

        response = await stream_model_response(model_with_tools, conversation)
        # print({"response1": response}, "\n\n")

        print()

        if response is None:
            break

        usage = response.usage_metadata or {}

        input_tokens += usage.get("input_tokens", 0)
        output_tokens += usage.get("output_tokens", 0)

        conversation.append(response)
        # print({"\n response2": response}, "\n\n")

        tool_calls = response.tool_calls

        # No tools needed: the assistant has answered.
        if not tool_calls:
            break

        # print("\n[Executing tools...]")

        tool_results = await execute_tools(tool_calls)

        conversation.extend(tool_results)

        # IF we have reached the limit, ask for a final
        # response without allowing another tool round
        if round_number == MAX_TOOL_ROUNDS - 1:
            needs_final_response = True

        if needs_final_response:
            print("\n[Generating final response...]")

        model_calls += 1

        final_response = await stream_model_response(model_with_tools, conversation)

        print()

        if final_response:
            usage = final_response.usage_metadata or {}

            input_tokens += usage.get("input_tokens", 0)
            output_tokens += usage.get("output_tokens", 0)

            conversation.append(final_response)
            break

    elapsed_ms = (time.perf_counter() - started_at) * 1000

    estimated_cost = (
        input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE
    ) / 1000000

    report = {
        "model": GEMINI_MODEL,
        "model_calls": model_calls,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "tool_calls": metrics["tool_calls"],
        "retries": metrics["retries"],
        "tool_errors": metrics["tool_errors"],
        "latency_ms": round(elapsed_ms, 2),
        "estimated_cost": round(estimated_cost, 8),
    }

    return report


# if __name__ == "__main__":
#     result = asyncio.run(run_assistant_turn(conversations, "Hi, what is the weather of dhaka and what is 20 INR to BDT? What is the current time in Dhaka?"))
#     print(result)
 