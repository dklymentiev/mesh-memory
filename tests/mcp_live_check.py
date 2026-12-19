"""Talk to a running Mesh through the installed `mesh-memory-mcp` command, as an AI client does.

Not a pytest module: CI runs it after the quick start. Needs Mesh on MESH_API_URL.
"""
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    async with stdio_client(StdioServerParameters(command="mesh-memory-mcp")) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("tools:", len((await session.list_tools()).tools))
            added = await session.call_tool("mesh_add", {
                "content": "We ship releases on Tuesdays", "tags": ["type:decision"]})
            assert not added.isError, added
            for _ in range(20):
                found = await session.call_tool("mesh_search", {"query": "what day do we release?"})
                if "Tuesdays" in found.content[0].text:
                    print("saved and found through MCP")
                    return
                await asyncio.sleep(1)
            raise SystemExit(f"not found: {found}")


asyncio.run(main())
