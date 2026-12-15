# import asyncio

import httpx
from langchain_core.tools import tool
from retry_with_tool_call import get_json, metrics
from schemas import WeatherInput


@tool(args_schema=WeatherInput)
async def get_weather(city: str) -> dict:
    """Get current weather information for a city"""

    metrics["tool_calls"] += 1

    async with httpx.AsyncClient() as client:
        location = await get_json(
            client,
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "en", "format": "json"},
        )

        results = location.get("results", [])

        if not results:
            # raise ValueError(f"City not found: {city}")
            return {
                "error": f"City '{city}' was not found. Please check the spelling or try a nearby major city."
            }

        place = results[0]


        weather = await get_json(
            client,
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "wind_speed_10m,"
                    "weather_code"
                ),
                "timezone": "auto",
            },
        )

        return {
            "city": place["name"],
            "country": place.get("country"),
            "timezone": weather.get("timezone"),
            "current": weather.get("current", {}),
        }


# async def main() -> None:
#     result = await get_weather.ainvoke({"city": "dafddfad"})
#     print(result)


# if __name__ == "__main__":
#     asyncio.run(main())
