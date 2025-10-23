# LangChain Tools CLI Agent (OpenRouter + Tavily + Math + Custom Tool)

A tiny terminal agent demonstrating LangChain tool-calling with:
- OpenRouter LLM (OpenAI-compatible API)
- Tavily web search
- Deterministic math evaluator
- Custom mock `ticker_info` tool
- Short rolling memory
- Verbose tool-call traces printed to terminal

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env
# Edit .env with your keys:
#  - OPENAI_API_KEY = <OpenRouter key>
#  - OPENAI_BASE_URL = https://openrouter.ai/api/v1
#  - TAVILY_API_KEY = <optional Tavily key>
```

## Run

```bash
python -m src.main
```

Type questions; try:

- `2*(3+7)/5`
- `Search for the latest on quantum error correction in simple terms.`
- `Get ticker info for TSLA`
- Type `exit` to quit.

## Notes

- Tool traces are printed because `AgentExecutor(verbose=True)`.
- Memory stores only the last N user/assistant turns.
- `ticker_info` is mock data (no network).
