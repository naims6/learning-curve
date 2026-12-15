from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from langchain_core.tools import tool
from retry_with_tool_call import metrics


@tool()
async def get_current_time(timezone: str) -> dict:
    """Get the current date and time in an IANA timezone."""

    metrics["tool_calls"] += 1

    try:
        zone = ZoneInfo(timezone)
    except ZoneInfoNotFoundError:
        raise ValueError("Invalid timezone. Use an IANA timezone such as Asia/Dhaka")

    now = datetime.now(zone)
    
    return {
        "timezone": timezone,
        "datetime": now.isoformat(),
        "date": now.date().isoformat(),
        "time": now.strftime("%H:%M:%S"),
    }
