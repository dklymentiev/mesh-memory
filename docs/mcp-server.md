<!-- mcp-name: io.github.dklymentiev/mesh-memory -->

# Mesh Memory MCP server

[Mesh](https://github.com/dklymentiev/mesh-memory) is a self-hosted memory that finds documents by meaning. This [MCP](https://modelcontextprotocol.io/) server lets Claude, Cursor, VS Code and other AI assistants read and write it.

The server talks to a running Mesh API, so start Mesh first: [Quick Start](https://github.com/dklymentiev/mesh-memory#quick-start).

## Connect

The commands use [uv](https://docs.astral.sh/uv/). Without it, run `pip install mesh-memory-mcp` and use `mesh-memory-mcp` as the command, with no arguments.

**Claude Code**

```bash
claude mcp add mesh -e MESH_API_URL=http://localhost:8000 -- uvx mesh-memory-mcp
```

**Claude Desktop** (`claude_desktop_config.json`) and **Cursor** (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "mesh": {
      "command": "uvx",
      "args": ["mesh-memory-mcp"],
      "env": { "MESH_API_URL": "http://localhost:8000" }
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`)

```json
{
  "servers": {
    "mesh": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mesh-memory-mcp"],
      "env": { "MESH_API_URL": "http://localhost:8000" }
    }
  }
}
```

If your Mesh API runs with `AUTH_REQUIRED=true`, also set `MESH_API_KEY`.

## Running standalone

```bash
# stdio transport (default)
uvx mesh-memory-mcp

# Streamable HTTP on port 8100
uvx mesh-memory-mcp --transport http --port 8100

# SSE
uvx mesh-memory-mcp --transport sse
```

## Available tools

Once connected, your AI assistant gets these tools:

| Tool | Description |
|------|-------------|
| `mesh_search` | Semantic search across all documents |
| `mesh_add` | Save a new document |
| `mesh_update` | Update document content or tags |
| `mesh_delete` | Delete a document |
| `mesh_get` | Retrieve a document by GUID |
| `mesh_bytag` | Find documents by exact tags |
| `mesh_focus` | Switch the active workspace |
| `mesh_versions` | Find version chain of a document |
| `mesh_projects` | List all projects with document counts |
| `mesh_stats` | Memory statistics |
| `mesh_recent` | Get recent documents |
| `mesh_tags` | List all tags with counts |
| `mesh_schema` | Show tag schema configuration |

## Available resources

| URI | Description |
|-----|-------------|
| `mesh://doc/{guid}` | Read any document as a markdown resource |

## Example conversation

After connecting Mesh to Claude Desktop:

> **You:** What decisions have we made about the database?
>
> **Claude:** *(uses mesh_search)* Found 3 decisions about databases:
> 1. Decided to use PostgreSQL for the project (Feb 21)
> 2. Chose pgvector over Pinecone for embeddings (Feb 18)
> 3. Set connection pool max to 10 (Feb 15)

> **You:** Save a note that we need to add connection timeout config
>
> **Claude:** *(uses mesh_add)* Saved: doc_a1b2c3d4

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `MESH_API_URL` | `http://localhost:8000` | Mesh API base URL |
| `MESH_API_KEY` | empty | API key (if AUTH_REQUIRED=true on server) |
| `MESH_WORKSPACE` | empty | Workspace to use by default |
| `MESH_MCP_PORT` | `8100` | Port for the `http` and `sse` transports |
