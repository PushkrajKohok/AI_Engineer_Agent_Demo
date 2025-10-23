from typing import List, Any
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from .config import OPENAI_API_KEY, OPENAI_BASE_URL, MODEL, MEMORY_TURNS, TAVILY_API_KEY
from .tools import build_tools, Toolset
from .memory import RollingMemory


SYSTEM_INSTRUCTIONS = """You are a helpful terminal AI agent.
- You can call tools when necessary.
- Prefer precise, cite-like answers when using search results.
- For math, use the math_evaluate tool with a clean expression.
- Keep answers concise unless the user asks for details.
- Always show intermediate reasoning succinctly, but DO NOT reveal hidden chain-of-thought.
"""

def _build_llm() -> ChatOpenAI:
    # ChatOpenAI uses OPENAI_* env vars under the hood; we pass explicitly
    return ChatOpenAI(
        model=MODEL,
        api_key=OPENAI_API_KEY,
        base_url=OPENAI_BASE_URL,
        temperature=0.2,
    )


class LangToolsAgent:
    def __init__(self):
        self.llm = _build_llm()
        self.memory = RollingMemory(max_turns=MEMORY_TURNS)
        toolset: Toolset = build_tools(TAVILY_API_KEY)
        self.tools = toolset.tools
        self.tool_names = toolset.names

        # Create agent with system prompt
        self.agent = create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=SYSTEM_INSTRUCTIONS
        )

    def run(self, user_input: str) -> str:
        # Build chat history messages
        chat_history = self.memory.to_langchain_messages()
        
        # Add current user input
        messages = chat_history + [{"role": "user", "content": user_input}]
        
        # Execute agent
        result = self.agent.invoke({"messages": messages})
        
        # Extract the final response
        if result and "messages" in result:
            last_message = result["messages"][-1]
            if hasattr(last_message, 'content'):
                response = last_message.content
            else:
                response = str(last_message)
        else:
            response = "I'm sorry, I couldn't process that request."
        
        # Update memory with last turn
        self.memory.add("user", user_input)
        self.memory.add("assistant", response)
        return response
