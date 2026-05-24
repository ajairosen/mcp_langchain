from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":['mathserver.py'],   #Clearly defined absolute path
                "transport":'stdio'
            },
            'weather':{
                'url':'http://localhost:8000/mcp',
                'transport':'streamable_http'
            }
        }
    )

    import os
    os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
    
    tools = await client.get_tools()
    model = ChatOpenAI(model='gpt-4o')
    agent = create_agent(
        model, tools
    )

    math_response = await agent.ainvoke(
        {'messages':[{'role':'user', 'content': "what's (3 + 5) x 12?"}]}
    )
    
    print("Math response:", math_response['messages'][-1].content)
    
asyncio.run(main())