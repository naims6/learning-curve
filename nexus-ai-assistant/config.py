import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]
GEMINI_MODEL = os.environ["GEMINI_MODEL"]

INPUT_PRICE = float(os.getenv("INPUT_PRICE_PER_MILLION", "0.1"))

OUTPUT_PRICE = float(os.getenv("OUTPUT_PRICE_PER_MILLION", "0.5"))

MAX_TOOL_ROUNDS = int(os.getenv("MAX_TOOL_ROUNDS", "4"))

TOOL_TIMEOUT = float(os.getenv("TOOL_TIMEOUT_SECONDS", "15"))
