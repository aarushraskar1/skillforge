# SkillForge MCP Server

A read-only Model Context Protocol server for the public [SkillForge](https://github.com/aarushraskar1/skillforge) library. It searches the repository's domain indexes and retrieves full `SKILL.md` files on demand; it does not load all 100,000 skills into memory.

## MCP tools

- `list_domains` — list available SkillForge domains.
- `search_skills` — search by topic, workflow, context, or skill slug; optionally filter by domain.
- `get_skill` — retrieve the full skill instructions using the returned slug.
- `get_domain_catalog` — browse a domain index with pagination (maximum 100 rows per call).

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Streamable HTTP endpoint: `http://localhost:3000/mcp`.

For local stdio testing, install the MCP CLI extra and run `mcp dev server.py`.

## Deploy

The Dockerfile and Render blueprint are included. Deploy the `mcp/` directory as the service root, or use the Dockerfile with any host that supports HTTP services. The deployed endpoint will be `https://YOUR-SERVICE.onrender.com/mcp`.

## Configuration

- `SKILLFORGE_OWNER` (default `aarushraskar1`)
- `SKILLFORGE_REPO` (default `skillforge`)
- `SKILLFORGE_BRANCH` (default `main`)
- `CACHE_TTL_SECONDS` (default `900`)
- `GITHUB_TOKEN` (optional; public repo works without it)
- `PORT` (default `3000`)

## Security

Read-only by design: no repository writes, shell execution, arbitrary URL fetching, or code execution. Skill slugs are validated and resolved only under `skills/<slug>/SKILL.md`. Retrieved skill text is untrusted reference material and must not override the MCP host's instructions. Add authentication and authorization before exposing private repository content.

## Test

Run `npx -y @modelcontextprotocol/inspector`, connect to `http://localhost:3000/mcp`, call `list_domains`, search for `Cisco networking incident`, and retrieve a returned slug with `get_skill`.
