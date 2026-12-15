from decimal import Decimal

import httpx
from langchain_core.tools import tool
from retry_with_tool_call import get_json, metrics
from schemas import CurrencyInput


@tool(args_schema=CurrencyInput)
async def convert_currency(amount: float, from_currency: str, to_currency: str) -> dict:
    """Convert an amount using the latest available refrence exchange rate."""

    metrics["tool_calls"] += 1

    base = from_currency.upper()
    quote = to_currency.upper()

    if base == quote:
        return {
            "amount": amount,
            "from": base,
            "to": quote,
            "rate": 1,
            "converted_amount": amount,
        }

    url = f"https://api.frankfurter.dev/v2/rate/{base}/{quote}"

    async with httpx.AsyncClient() as client:
        data = await get_json(client, url)

    # print({"data": data}, "\n\n")
    rate = Decimal(str(data["rate"]))
    converted = Decimal(str(amount)) * rate

    return {
        "amount": amount,
        "from": base,
        "to": quote,
        "rate": str(rate),
        "converted_amount": str(converted.quantize(Decimal("0.01"))),
        "rate_date": data["date"],
        "note": "Reference exchange rate, not a guaranteed transaction rate.",
    }
