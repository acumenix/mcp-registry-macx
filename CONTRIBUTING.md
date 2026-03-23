# Contributing to MCP Registry

Thanks for helping grow the community-maintained MCP server registry! Every PR makes this resource more useful for the entire MCP ecosystem.

## Adding a New Server

### Step 1: Create a JSON entry

Create a new file in the `registry/` directory named `<server-id>.json`. Use the following schema:

```json
{
  "id": "your-server-id",
  "name": "Human-Readable Server Name",
  "description": "One or two sentence description of what this server does.",
  "author": "github-username-or-org",
  "repo": "https://github.com/org/repo",
  "npm": "@scope/package-name",
  "install": "REQUIRED_ENV_VAR=value npx -y @scope/package-name",
  "protocol_version": "2024-11-05",
  "tools": ["tool_one", "tool_two", "tool_three"],
  "prompts": [],
  "resources": [],
  "tags": ["tag1", "tag2"],
  "clients": ["claude-desktop", "cline", "cursor"],
  "verified": false,
  "submitted": "YYYY-MM-DD"
}
```

### Field Reference

| Field | Required | Description |
|-------|----------|-------------|
| `id` | ✅ | Unique slug, lowercase, hyphens only |
| `name` | ✅ | Human-readable display name |
| `description` | ✅ | Clear, one-sentence description |
| `author` | ✅ | GitHub username or org that maintains this |
| `repo` | ✅ | Full URL to the repository |
| `npm` | ❌ | npm package name if published |
| `install` | ✅ | Working install/run command (include env vars) |
| `protocol_version` | ✅ | MCP protocol version (usually `2024-11-05`) |
| `tools` | ✅ | Array of tool names exposed by this server |
| `prompts` | ❌ | Array of prompt names (can be empty array) |
| `resources` | ❌ | Array of resource names (can be empty array) |
| `tags` | ✅ | Descriptive tags for discovery |
| `clients` | ✅ | Compatible clients: `claude-desktop`, `cline`, `cursor`, `zed` |
| `verified` | ✅ | Set `false` for new submissions (maintainers will verify) |
| `submitted` | ✅ | Date submitted in `YYYY-MM-DD` format |

### Step 2: Validate your JSON

Make sure your JSON is valid:

```bash
python3 -c "import json; json.load(open('registry/your-server-id.json')); print('Valid!')"
```

### Step 3: Open a Pull Request

Title format: `Add: <Server Name> MCP Server`

In your PR description, briefly explain:
- What the server does
- Any required API keys or services
- Whether you're the author or just submitting a community find

## Updating an Existing Server

Found outdated info? Open a PR with the title: `Update: <Server Name>` and describe what changed.

## Quality Standards

- **Working installs only** — test the install command before submitting
- **Real tools** — list actual tool names, not made-up ones
- **No spam** — don't submit servers that are just thin wrappers around existing entries
- **Open source preferred** — closed-source submissions are accepted but must have clear docs

## Need Help?

Open an issue or ping us in the [r/mcp subreddit](https://www.reddit.com/r/mcp/).
