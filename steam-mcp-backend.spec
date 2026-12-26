import sys, os
site_pkgs = os.path.abspath('.venv/Lib/site-packages')
if site_pkgs not in sys.path:
    sys.path.insert(0, site_pkgs)
# -*- mode: python ; coding: utf-8 -*-
# Tauri sidecar â€” single-file backend (FastAPI + MCP on :11020)
from PyInstaller.building.build_main import Analysis, EXE, PYZ
from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata

datas = [
    ("src/steam_mcp/skills", "steam_mcp/skills"),
    ("pyproject.toml", "."),
    *collect_data_files("prefab_ui"),  # the card renderer page
]
for pkg in ("fastmcp", "fastapi", "uvicorn", "pydantic", "starlette", "httpx", "prefab_ui", "structlog", "mcp"):
    try:
        datas += copy_metadata(pkg)
    except Exception:
        pass

# FastMCP and mcp import these by name at run time.
hiddenimports_extra = ["mcp", "mcp.types", "joserfc", "joserfc.jwk", "joserfc.jwt", "cachetools"]
for pkg in ("key_value", "steam_mcp"):
    hiddenimports_extra += collect_submodules(pkg)

a = Analysis(
    ["run_server.py"],
    pathex=["src"],
    binaries=[],
    
    datas=datas,
    hiddenimports=[
        "uvicorn.logging",
        "uvicorn.loops",
        "uvicorn.loops.asyncio",
        "uvicorn.protocols",
        "uvicorn.protocols.http",
        "uvicorn.protocols.http.httptools_impl",
        "uvicorn.protocols.http.h11_impl",
        "uvicorn.lifespan",
        "uvicorn.lifespan.on",
        "steam_mcp.mcp.tools.portmanteau",
        "steam_mcp.mcp.tools.prefab",
        "steam_mcp.mcp.tools.help",
        "steam_mcp.mcp.tools.agentic",
        "steam_mcp.mcp.tools.prompts",
        "steam_mcp.mcp.tools.resources",
        "_strptime",
        *hiddenimports_extra,
    ],
hookspath=[],
    
    hooksconfig={},
    runtime_hooks=[],
    excludes=["playwright"],
    noarchive=True,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    
    name="steam-mcp-backend",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)












