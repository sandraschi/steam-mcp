import argparse
import os
import sys

import uvicorn
from fastmcp import FastMCP

from .config import settings


def run_server(mcp_instance: FastMCP, server_name: str = "steam-mcp") -> None:
    parser = argparse.ArgumentParser(description=f"Run {server_name}")
    parser.add_argument("--http", action="store_true", help="Run FastAPI + MCP HTTP via uvicorn")
    parser.add_argument("--stdio", action="store_true", help="Run MCP over STDIO")
    parser.add_argument(
        "--port", type=int, default=int(os.getenv("MCP_PORT") or settings.backend_port), help="HTTP port"
    )
    parser.add_argument("--host", type=str, default=settings.host, help="Bind address")
    args = parser.parse_args()

    if args.http or (os.getenv("MCP_TRANSPORT", "").lower() == "http" and not args.stdio):
        uvicorn.run(
            "steam_mcp.server:app",
            host=args.host,
            port=args.port,
            log_level=settings.log_level or "info",
        )
    else:
        print(f"Starting {server_name} via STDIO...", file=sys.stderr)
        mcp_instance.run(transport="stdio")
