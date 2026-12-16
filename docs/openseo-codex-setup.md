# OpenSEO MCP setup for Codex in Orca

This repo now has the OpenSEO MCP server configured for Codex:

- `.codex/config.toml` adds `openseo` at `https://app.openseo.so/mcp`.
- `.mcp.json` gives Orca the same server definition so Orca can show it in **Settings → Repository → MCP servers**.

## What Codex should do

Codex, run these steps in this repo:

1. Read `.codex/config.toml` and confirm the `[mcp_servers.openseo]` table points to `https://app.openseo.so/mcp`.
2. In the terminal, run:
   ```bash
   codex mcp login openseo
   ```
   Complete the OpenSEO sign-in in the browser. If Codex says it cannot find `openseo`, restart the Codex session in Orca and run the command again.
3. Run `codex mcp list` and confirm that `openseo` is connected.
4. Start a new Codex chat and ask: "Use OpenSEO to check my connection and list my projects."
5. If OAuth does not work, create an API key in OpenSEO under **Settings → API keys**, save it as `OPENSEO_API_KEY` in the Orca environment, and set `bearer_token_env_var = "OPENSEO_API_KEY"` under the `[mcp_servers.openseo]` table. Do not commit the key.

## What to do in Orca

Orca is a desktop app, so it must be opened on the computer that runs Codex.

1. In Orca, open **Settings → MCP servers**.
2. Choose **Add server → Custom server**.
3. Paste the `mcpServers` block from `.mcp.json`, or paste:
   ```
   codex mcp add openseo --url https://app.openseo.so/mcp
   ```
4. Turn OpenSEO on for **Codex**, then select **Sign in** and approve the OpenSEO account and workspace.
5. Open a new Codex session in this repo. The server list should show OpenSEO as connected.

## Scope

OpenSEO MCP connects to Codex (and to Orca's agent sessions). It does not attach to the Freebuff chat that wrote this file. This cloud workspace has no Orca app, Orca CLI runtime, or Codex login, so the sign-in must be done on your computer.
