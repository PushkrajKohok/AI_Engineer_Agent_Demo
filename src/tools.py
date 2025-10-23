from typing import Any, List
from dataclasses import dataclass
import ast
import operator as op
from langchain.tools import tool

# Tavily search
try:
    from langchain_tavily import TavilySearchResults
except ImportError:
    try:
        from langchain_community.tools.tavily_search import TavilySearchResults
    except ImportError:
        TavilySearchResults = None


# ---------- Math Tool (safe, deterministic) ----------
# Allowed operators
_ALLOWED = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
    ast.Mod: op.mod,
    ast.FloorDiv: op.floordiv,
}

def _eval_node(node):
    if isinstance(node, ast.Num):  # type: ignore[attr-defined]
        return node.n
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_eval_node(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    raise ValueError("Unsupported expression")

@tool("math_evaluate", return_direct=False)
def math_evaluate(expr: str) -> str:
    """Evaluate a pure arithmetic expression (supports +, -, *, /, **, %, //, parentheses)."""
    try:
        node = ast.parse(expr, mode="eval")
        result = _eval_node(node)
        # Canonicalize float formatting to be deterministic
        if isinstance(result, float):
            return f"{result:.10g}"
        return str(result)
    except Exception as e:
        return f"Error: could not evaluate expression: {e}"


# ---------- Custom Tool: ticker_info (mock) ----------
MOCK_TICKERS = {
    "AAPL": {"price": 225.31, "currency": "USD", "name": "Apple Inc."},
    "GOOG": {"price": 172.78, "currency": "USD", "name": "Alphabet Inc."},
    "TSLA": {"price": 248.05, "currency": "USD", "name": "Tesla, Inc."},
}

@tool("ticker_info", return_direct=False)
def ticker_info(symbol: str) -> str:
    """Return mock ticker info for a stock symbol, e.g., 'AAPL'."""
    key = symbol.strip().upper()
    if key in MOCK_TICKERS:
        data = MOCK_TICKERS[key]
        return f"{key} | {data['name']} | {data['price']} {data['currency']} (mock)"
    return f"{key} | Unknown ticker (mock dataset)."


# ---------- Tavily Tool (web search) ----------
def build_tavily_tool(api_key: str):
    if TavilySearchResults is None:
        return None
    return TavilySearchResults(
        max_results=5,
        tavily_api_key=api_key,
        search_depth="basic",
    )


# ---------- Tool registry ----------
@dataclass
class Toolset:
    tools: List[Any]
    names: List[str]


def build_tools(tavily_api_key: str | None) -> Toolset:
    tools = [math_evaluate, ticker_info]
    if tavily_api_key:
        tavily_tool = build_tavily_tool(tavily_api_key)
        if tavily_tool:
            tools.append(tavily_tool)

    return Toolset(tools=tools, names=[t.name for t in tools])
