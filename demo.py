#!/usr/bin/env python3
"""
Demo script to test the LangChain Tools CLI Agent functionality
"""

from src.tools import math_evaluate, ticker_info, build_tools
from src.memory import RollingMemory

def test_math_tool():
    """Test the math evaluator tool"""
    print("🧮 Testing Math Tool:")
    test_cases = [
        "2*(3+7)/5",
        "10**2 + 5*3",
        "sqrt(16) + 2**3",
        "15 % 4"
    ]
    
    for expr in test_cases:
        try:
            result = math_evaluate.invoke({"expr": expr})
            print(f"  {expr} = {result}")
        except Exception as e:
            print(f"  {expr} = Error: {e}")

def test_ticker_tool():
    """Test the ticker info tool"""
    print("\n📈 Testing Ticker Tool:")
    symbols = ["AAPL", "GOOG", "TSLA", "INVALID"]
    
    for symbol in symbols:
        result = ticker_info.invoke({"symbol": symbol})
        print(f"  {symbol}: {result}")

def test_memory():
    """Test the rolling memory"""
    print("\n🧠 Testing Memory:")
    memory = RollingMemory(max_turns=3)
    
    # Add some conversation
    memory.add("user", "Hello")
    memory.add("assistant", "Hi there!")
    memory.add("user", "What's 2+2?")
    memory.add("assistant", "2+2 equals 4")
    memory.add("user", "Thanks")
    memory.add("assistant", "You're welcome!")
    
    print(f"  Memory buffer size: {len(memory._buf)}")
    print(f"  Memory messages: {len(memory.to_langchain_messages())}")
    
    # Show the messages
    for i, (role, content) in enumerate(memory._buf):
        print(f"    {i+1}. {role}: {content}")

def test_tool_registry():
    """Test the tool registry"""
    print("\n🔧 Testing Tool Registry:")
    toolset = build_tools(None)  # No Tavily key for demo
    
    print(f"  Available tools: {toolset.names}")
    print(f"  Number of tools: {len(toolset.tools)}")
    
    for tool in toolset.tools:
        print(f"    - {tool.name}: {tool.description}")

def main():
    """Run all tests"""
    print("=" * 60)
    print("🚀 LangChain Tools CLI Agent - Demo")
    print("=" * 60)
    
    try:
        test_math_tool()
        test_ticker_tool()
        test_memory()
        test_tool_registry()
        
        print("\n✅ All tests completed successfully!")
        print("\nTo run the full agent:")
        print("  python -m src.main")
        print("\nMake sure to set your API keys in .env file first!")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        exit(1)

if __name__ == "__main__":
    main()
