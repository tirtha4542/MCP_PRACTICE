import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
load_dotenv()


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )
    tools = await client.get_tools()
    model = ChatMistralAI(model="mistral-large-latest")
    agent = create_react_agent(model, tools)
    result = await agent.ainvoke(
        {"messages": [("human", "What is (5 + 3)*(3-4)? Also, what's the weather in London?")]}
    )
    for msg in result["messages"]:
        msg.pretty_print()


if __name__ == "__main__":
    asyncio.run(main())
