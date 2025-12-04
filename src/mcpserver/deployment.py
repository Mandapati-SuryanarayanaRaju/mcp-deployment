# import FastMCP from the mcp.server.fastmcp module
from mcp.server.fastmcp import FastMCP

# Create an instance of FastMCP
mcp = FastMCP("mcp-sum-example")

# A tool that sums a list of integers
@mcp.tool(name="sum_numbers")
def sum_numbers(numbers: list[int]) -> int:
    """
    Returns the sum of a list of integers provided as input.
    Args:
        numbers (list[int]): A list of integers to be summed.
    """
    return sum(numbers)