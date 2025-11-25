# from mcp.server.fastmcp import FastMCP
import sys

from fastmcp import FastMCP
from fastapi import FastAPI
from database import CUSTOMERS, ORDERS, ITEMS

app = FastAPI()
"""
    name: name of the server
    instructions: description of how to interact with the server
    version: version string for server
    website url: URL for your website
    """
mcp = FastMCP("Webstore tools")


@mcp.tool
def get_customer_info(customer_id: str) -> str:
    """Given a customer id get the customer info
    The return type is in the format:

    Name: <Name of the customer>
    Email: <Email of the customer>
    Phone Number: <Phone number of the customer>

    """
    customer = CUSTOMERS.get(customer_id, None)

    if customer is None:
        raise ValueError("Invalid customer id")

    return f"""
        Name: {customer["name"]}
        Email: {customer["email"]}
        Phone Number: {customer["mobile"]}
    """


if __name__ == "__main__":
    transport = sys.argv[1]
    if transport == "http":
        mcp.run(transport="http", port=8000)
    elif transport == "stdio":
        mcp.run(transport="stdio")
