<p align="center">
  <img src="https://img.shields.io/badge/python-3.12+-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/fastmcp-3.2+-purple" alt="FastMCP">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/version-0.3.3-blue" alt="Version">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Port_Backend-11020-blueviolet" alt="Backend Port">
  <img src="https://img.shields.io/badge/Port_Frontend-11021-blueviolet" alt="Frontend Port">
  <img src="https://img.shields.io/badge/MCP_HTTP-%2Fmcp-ff69b4" alt="MCP Path">
</p>

# Steam-MCP

FastMCP 3.2 portmanteau server for Valve Steam — profile, library, stats, store, Workshop, and Steamworks publishing. React dashboard with hybrid AI chat, Prefab UI cards, fleet discovery, and Tauri native shell.

## Quick Install

**Desktop app (Windows):** download `steam-mcp-0.3.3-setup.exe` from the
[latest release](https://github.com/sandraschi/steam-mcp/releases/latest) and run it. The installer is not signed, so
Windows SmartScreen warns about it: choose **More info > Run anyway**. The app brings its own backend (port 11338), so
Python is not needed.

**Claude Desktop:** download `steam-mcp-0.3.3.mcpb` from the same page and open it with Claude Desktop. It needs
[uv](https://docs.astral.sh/uv/).

Store search, news and player counts work without a key. Profile, library and Workshop need a Steam Web API key from
[steamcommunity.com/dev/apikey](https://steamcommunity.com/dev/apikey). The Claude Desktop bundle asks for it. For the
desktop app set it once as a user environment variable and restart the app:

```powershell
setx STEAM_API_KEY "your-key"
setx STEAM_ID "7656119xxxxxxxxxx"
```

To run it from source, see [Development](docs/DEVELOPMENT.md#run-from-source). A source checkout serves MCP over HTTP at
`http://localhost:11020/mcp` and can be added to the Claude Desktop config like this:

```json
{
  "mcpServers": {
    "steam": {
      "command": "uv",
      "args": ["--directory", "path/to/steam-mcp", "run", "steam-mcp"],
      "env": { "STEAM_API_KEY": "...", "STEAM_ID": "..." }
    }
  }
}
```

Full install reference: [INSTALL.md](INSTALL.md) (also see [AGENT_INSTALL_REFERENCE.md](https://github.com/sandraschi/mcp-central-docs/blob/main/standards/AGENT_INSTALL_REFERENCE.md) in fleet standards).

## What You Can Do

- *"Search for Godot games on Steam"*
- *"How many players are in Team Fortress 2 right now?"*
- *"Show my game library with playtime"*
- *"What are the latest updates for Cyberpunk 2077?"*

## Documentation

| Doc | Contents |
|-----|----------|
| [Installation](INSTALL.md) | All install methods, prerequisites |
| [Configuration](docs/CONFIGURATION.md) | Environment variables, Steam auth |
| [Tool Reference](docs/TOOLS.md) | All portmanteau tools and operations |
| [Steam Publishing](https://github.com/sandraschi/mcp-central-docs/blob/main/docs/gamedev/STEAM_PUBLISHING.md) | Steamworks setup, Direct fee, credentials |
| [Development](docs/DEVELOPMENT.md) | Contributing, local setup, standards |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues and fixes |
| [Fleet Project Page](https://github.com/sandraschi/mcp-central-docs/blob/main/projects/steam-mcp/README.md) | Central docs overview |

## Cross-Fleet Pipeline

Steam-MCP is the publishing backend for **godot-mcp** — the fleet's Godot game builder. Export Windows builds from Godot, stage them in the fleet exchange, and upload via SteamPipe:

```
godot-mcp (export + stage) → steam-mcp (VDF + steamcmd upload)
```

See [godot-mcp Ship to Steam](https://github.com/sandraschi/godot-mcp/blob/main/docs/ship-to-steam.md) and [STEAM_PUBLISHING.md](https://github.com/sandraschi/mcp-central-docs/blob/main/docs/gamedev/STEAM_PUBLISHING.md) in mcp-central-docs.

## Requirements

- Desktop app: Windows 10 or 11 with the WebView2 runtime (part of Windows 11 and of Microsoft Edge)
- From source or as a Claude Desktop bundle: Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- Steam Web API key for profile/library/workshop tools
- SteamCMD for publishing operations (optional)

## License

MIT
