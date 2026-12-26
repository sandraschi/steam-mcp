"""Entry point for PyInstaller-bundled steam-mcp backend (Tauri sidecar)."""

import _strptime  # noqa: F401 -- PyInstaller must bundle this eagerly
import os
import sys

sys.path.insert(0, ".")
if getattr(sys, "frozen", False):
    meipass = getattr(sys, "_MEIPASS", "")
    if meipass:
        os.environ.setdefault("STEAM_MCP_REPO_ROOT", meipass)

from steam_mcp.server import mcp  # registers the tools; also makes PyInstaller bundle the HTTP app
from steam_mcp.transport import run_server

if __name__ == "__main__":
    run_server(mcp, "steam-mcp")
