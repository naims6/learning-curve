import asyncio
import logging

import httpx

logger = logging.getLogger(__name__)

metrics = {"tool_calls": 0, "retries": 0, "tool_errors": 0}


async def get_json(client: httpx.AsyncClient, url: str, params: dict | None = None):
    for attempt in range(3):
        try:
            response = await client.get(url, params=params, timeout=10)

            # retry only transient HTTP erros.
            if response.status_code in (429, 500, 502, 503, 504):
                response.raise_for_status()

            response.raise_for_status()
            return response.json()

        except (httpx.TimeoutException, httpx.TransportError):
            if attempt == 2:
                raise

        except httpx.HTTPStatusError as error:
            status = error.response.status_code

            if status not in (429, 500, 502, 503, 504):
                raise

            if attempt == 2:
                raise

            metrics["retries"] += 1

            delay = 2**attempt

            logger.warning(
                "Transient API failure. Retry %s in %s seconds", attempt + 1, delay
            )

            await asyncio.sleep(delay)
        raise RuntimeError("Request failed after retries")
