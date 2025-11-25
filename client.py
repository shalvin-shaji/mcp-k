import asyncio
from fastmcp import Client


client = Client("http://localhost:8000/mcp")


async def call_tool(customer_id: str):
    async with client:
        result = await client.call_tool(
            "get_customer_info", {"customer_id": customer_id}
        )
        print(result)


asyncio.run(call_tool("cust1"))
