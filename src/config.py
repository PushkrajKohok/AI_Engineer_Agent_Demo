import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # OpenRouter key goes here
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

# Choose a solid tool-calling model available on OpenRouter.
# You can override via .env if needed.
MODEL = os.getenv("MODEL", "anthropic/claude-3.5-sonnet")

# Tavily
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Memory length (turns kept)
MEMORY_TURNS = int(os.getenv("MEMORY_TURNS", "6"))
