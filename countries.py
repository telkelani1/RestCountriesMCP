from fastmcp import FastMCP
import requests

mcp = FastMCP("My MCP Server")

BASE_URL = "https://restcountries.com/v3.1/name"



@mcp.tool
def get_capital_city(country_name: str) -> object:
    url = f"{BASE_URL}/{country_name}"
    response = requests.get(url)
    return response.json()[0]["capital"]

@mcp.tool
def get_currency(country_name: str) -> object:
    url = f"{BASE_URL}/{country_name}"
    response = requests.get(url)
    return response.json()[0]["currencies"]


if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
