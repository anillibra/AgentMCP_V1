# click: For building command-line interfaces (CLI), such as --port and --log-level
import click

# logging: Standard Python module for displaying log messages to stdout/stderr
import logging

# sys: For exiting the program in case of errors (e.g., sys.exit(1))
import sys

# BaseModel and Field: From pydantic, used for structured input/output validation
from pydantic import BaseModel, Field

# FastMCP: High-level abstraction that makes it easy to create and run MCP servers
from fastmcp import FastMCP

@click.command()  # Defines a CLI command
@click.option("--port", default=6000, help="Port number to run the server on")
@click.option("--log-level", default="DEBUG", help="Logging level (e.g., DEBUG, INFO)")
def main(port: int, log_level: str) -> None:
    # Set up logging
    logging.basicConfig(level=getattr(logging, log_level.upper()), format='%(asctime)s - %(levelname)s - %(message)s')

    # Run the MCP server with streamable-http transport
    mcp = FastMCP(
        "MAth serrver",
        host="localhost",
        port=port,
        stateless_http=True,
    )

    @mcp.tool(description="Adds two numbers", title="Add Numbers")
    def add_numbers(a:int, b:int) -> int:
        return (a + b) # Perform addition
        


    # Run the Server
    # This starts the FastMCP server with streamable HTTP transport
    # It listens on /mcp endpoint and responds to JSON-RPC requests
    mcp.run(transport="streamable-http")

if __name__ == "__main__":
    main()
