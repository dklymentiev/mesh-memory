"""The MCP server: what it offers, what the docs promise, and the package metadata."""
import json
import sys
import tomllib
from pathlib import Path

import mesh_mcp
import pytest

import mesh

ROOT = Path(__file__).parent.parent


async def test_documented_tools_match_the_server():
    tools = {t.name for t in await mesh_mcp.mcp.list_tools()}
    for doc in ("README.md", "docs/mcp-server.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        missing = {t for t in tools if f"| `{t}` |" not in text}
        assert not missing, f"{doc} does not list {missing}"
    assert f"MCP Server ({len(tools)} tools)" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_one_version_everywhere():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    server = json.loads((ROOT / "server.json").read_text())
    assert {project, mesh.__version__, mesh_mcp.__version__, server["version"],
            server["packages"][0]["version"]} == {project}


@pytest.mark.parametrize("transport, runs", [("http", "streamable-http"), ("sse", "sse")])
def test_port_reaches_the_server(monkeypatch, transport, runs):
    started = []
    monkeypatch.setattr(mesh_mcp.mcp, "run", lambda transport: started.append(transport))
    monkeypatch.setattr(sys, "argv", ["mesh-memory-mcp", "--transport", transport, "--port", "9123"])
    mesh_mcp.main()
    assert (started, mesh_mcp.mcp.settings.port) == ([runs], 9123)
