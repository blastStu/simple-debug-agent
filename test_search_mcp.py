# test_search_mcp.py — test client for the search MCP server.
#
# Connects directly to search_server.py over stdio, bypassing the agent
# entirely. Useful for verifying that the MCP server and web_search tool
# are working before involving the model.
#
# Run with:
#   uv run python test_search_mcp.py
#
# search_server.py does NOT need to be running first — this script
# spawns it automatically as a subprocess.

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Queries to send to the web_search tool. Add more strings here to test
# additional searches in a single run.
QUERIES = [
    "BBC news headlines today",
]


async def main():
    # StdioServerParameters tells the MCP client how to launch the server.
    # sys.executable ensures the same Python interpreter (and venv) is used.
    params = StdioServerParameters(command=sys.executable, args=["search_server.py"])

    # stdio_client spawns the server process and opens the stdio pipes.
    # ClientSession handles the MCP handshake and message framing.
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:

            # initialize() performs the MCP handshake with the server.
            await session.initialize()

            # list_tools() asks the server what tools it exposes.
            tools = await session.list_tools()
            print(f"Connected. Available tools: {[t.name for t in tools.tools]}\n")

            for query in QUERIES:
                print(f"=== Query: {query!r} ===")

                # call_tool() invokes the named tool with the given arguments.
                # The result is a list of content blocks (usually just one).
                result = await session.call_tool("web_search", {"query": query})
                for block in result.content:
                    if hasattr(block, "text"):
                        print(block.text)
                print()


asyncio.run(main())
