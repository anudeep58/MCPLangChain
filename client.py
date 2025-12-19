from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

import asyncio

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
            }
        }
    )

    # Critical: await the async method!
    tools = await client.get_tools()
    print(f"Loaded {len(tools)} tools: {[t.name for t in tools]}")

    model = ChatGroq(model="llama-3.1-70b-versatile")  # or whatever you prefer

    agent_executor = create_react_agent(model, tools)

    # Test math
    math_response = await agent_executor.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]}
    )
    print("Math response:", math_response['messages'][-1].content)

    # Test weather
    weather_response = await agent_executor.ainvoke(
        {"messages": [{"role": "user", "content": "what is the weather in california right now?"}]}
    )
    print("Weather response:", weather_response['messages'][-1].content)

asyncio.run(main())