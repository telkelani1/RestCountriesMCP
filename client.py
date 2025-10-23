import asyncio
from fastmcp import Client


client = Client("http://localhost:8000/mcp")

async def get_capital_city(country_name: str):
    async with client:
        result = await client.call_tool("get_capital_city", {"country_name": country_name})
        print(result.data)

async def get_currency(country_name):
    async with client:
        result = await client.call_tool("get_currency", {"country_name":country_name})
        print(result.data)


#asyncio.run(get_capital_city("Germany"))
asyncio.run(get_currency("Germany"))