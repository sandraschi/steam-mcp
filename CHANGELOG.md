# Changelog

## [0.3.3] - 2026-12-26

### Changed
- The desktop app uses its own port 11338, so it runs beside the development servers on 11020/11021.

### Added
- `.env.example` with every setting the server reads.
- `GET /api/v1/request-log`: method, path and status of recent requests, used by the installer test.

### Fixed
- On a PC without Ollama the dashboard switched to "Offline" although the server was running.
- Dashboard shows the real version instead of a fixed 0.2.0; the connection status is readable, and screen readers no longer read
  the menu icons.
- `steam_publish`: `checklist`, `monetization`, `generate_vdf` and the three upload operations failed on every call.
  They work again and use the app ID, depot ID, folder and branch from the call.
- Over stdio (Claude Desktop, Cursor) every tool that calls Steam failed with "HTTP client not initialized".
- The HTTP endpoint `/mcp` answered every request with an error 500.
- The Claude Desktop bundle had no list of its dependencies and did not pass on the Steam key and ID it asks for.
- The Logs page asked the wrong port and stayed empty in the desktop app.
- The packaged backend lacked the MCP tools in stdio mode and the skill file.
- The desktop app opened a console window for its backend.
- The installer build could copy the developer's own `.env` into the installer. It now takes `.env.example` only.
- Closing the desktop app left its backend server running, and the next start used that old server, also after
  an update (fleet BUG-136). The app now stops the whole backend on exit, and at startup removes a server that an
  earlier run left behind. Dev servers and services on the port are not touched.
- The desktop app reports when another program holds its port. It used to say "ready" and show the other server.

## 0.3.2 (2026-06-27)

### Fixed
- **Critical: server failed to start** — created missing `activity_log.py`, `publish_tool.py`, fixed `services/publish.py` self-import (three `ModuleNotFoundError` bugs)
- Hardcoded version strings `"0.2.0"` in User-Agent and `steam_system` status — now use `__version__`
- `fleet_exchange_root` default path was hardcoded to `D:/Dev/repos/_exchange` — now uses env var or empty
- `glama.json` discovery URLs pointed to `127.0.0.1` — now use relative paths

### Added
- **`steam_publish` portmanteau** — Steamworks checklist, VDF generation, SteamPipe upload (dry_run default): `status`, `checklist`, `monetization`, `validate_build`, `generate_vdf`, `upload_build`, `upload_prerelease`, `upload_release`
- Publish service package with fleet exchange paths
- godot-mcp cross-fleet: `STEAM_MCP_URL` + 7 ship tools, `/ship-steam` UI
- `steam_publish` intent matching in rule-based chat

### Changed
- All tool descriptions expanded with detailed usage context examples — improves Glama TDQS score
- `glama.json` now includes all 14 tools with rich descriptions

## 0.3.1 (2026-05-31)

- Fleet SOTA completion: `/.well-known/mcp/manifest.json`, `/api/capabilities`
- MCPB `assets/prompts/` (system, user, examples, workflows, troubleshooting) + `assets/icon.png`
- `install-mcp.ps1`, `.mcpbignore`, enhanced `manifest.json`
- `scripts/generate_llms_full.py`, CI MCPB artifact, release workflow (MCPB + Windows Tauri)
- Webapp `VITE_API_BASE` for Tauri production; tool versions via `TOOL_VERSION`
- `glama.json` discovery URLs; deprecated legacy `mcpb.json` stub

## 0.3.0 (2026-05-31)

- Hybrid web chat: Ollama/OpenAI-compatible LLM router + rule fallback (`STEAM_CHAT_MODE`)
- REST: `/api/llm/models`, `/api/llm/configure`
- FastMCP `SkillsDirectoryProvider` wired in server
- MCPB: `manifest.json`, `build_mcpb.py`, `just mcpb-pack`
- Tauri 2 native scaffold: sidecar spec, `native/build.ps1`, fleet-aligned layout
- Prefab: `show_workshop_card`, `STEAM_PREFAB_APPS` toggle
- Docs: expanded `llms.txt`, `llms-full.txt`, `AGENTS.md`

## 0.2.1 (2026-05-31)

- Chat orchestrator (`/api/chat`) with Ask Steam + tool console UI
- Tauri native scaffold README (deferred build)
- Fleet launcher `starts/steam-mcp-start.bat`

## 0.2.0 (2026-05-31)

- **Breaking:** Replaced 14 atomic tools with 6 portmanteau tools + help/agentic/prefab
- Added `steam_store(operation='reviews')`, `steam_library(operation='wishlist')`, `steam_workshop(operation='item_details')`
- FastMCP 3.2: prompts, resources, prefab-ui cards, `agentic_steam_workflow`
- Shared httpx client lifespan, structlog, markdown formatters
- Webapp: Chat tool console, live Games/Profile pages, Settings connectivity tests
- Fleet: `llms.txt`, `glama.json`, `mcpb.json`, CI, pytest, pre-commit
- Docs aligned with mcp-central-docs SOTA bash

## 0.1.0 (2026-05-25)

- Initial release: 14 atomic MCP tools
- FastAPI + React dashboard on ports 11020/11021


