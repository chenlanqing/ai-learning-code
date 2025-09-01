import asyncio
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from mcp_use import MCPAgent, MCPClient


load_dotenv()  # 🔑 Load API keys

# 1️⃣ Describe which MCP servers you want.  Here we spin up Playwright in a headless browser.
CONFIG = {
    "mcpServers": {
        "playwright": {
            "command": "npx",
            "args": ["@playwright/mcp@latest"],
            "env": {"DISPLAY": ":1"}  # required if you run inside Xvfb / CI
        }
    }
}

async def main():
    client = MCPClient.from_dict(CONFIG)
    llm = ChatOpenAI(
        model="deepseek-ai/DeepSeek-V3.1",
        api_key=os.getenv("SILICONFLOW_API_KEY"),  # if you prefer to pass api key in directly instaed of using env vars
        base_url="https://api.siliconflow.cn/v1",
    )

    # 2️⃣ Wire the LLM to the client
    agent = MCPAgent(llm=llm, client=client, max_steps=20)

    # 3️⃣ Ask something that requires real web browsing
    result = await agent.run("Find the best specialty coffee in Berlin using Google Search")
    print("\n🔥 Result:", result)

    # 4️⃣ Always clean up running MCP sessions
    await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(main())