from convert_currency import convert_currency
from get_current_time import get_current_time
from get_weather import get_weather

TOOLS = [get_weather, convert_currency, get_current_time]

TOOL_MAP = {tool.name: tool for tool in TOOLS}
