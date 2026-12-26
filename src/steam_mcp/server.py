import os
from contextlib import asynccontextmanager
from pathlib import Path

import structlog
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import __version__
from .client import close_client, init_client
from .config import settings
from .mcp import tools as _tools  # noqa: F401 - triggers @mcp.tool registration
from .mcp.registry import mcp
from .request_log import setup_request_log
from .web import setup_webapp

logger = structlog.get_logger("steam-mcp")


def _register_skills_provider() -> None:
    try:
        from fastmcp.server.providers.skills import SkillsDirectoryProvider
    except ImportError:
        return
    roots = Path(__file__).resolve().parent / "skills"
    if not roots.is_dir():
        return
    try:
        mcp.add_provider(SkillsDirectoryProvider(roots=roots))
    except (OSError, UnicodeError, ValueError) as exc:
        logger.warning("skills_provider_skipped", error=str(exc))


_register_skills_provider()


_mcp_asgi = mcp.http_app(path="/")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_client()
    logger.info("steam_mcp_started", port=settings.backend_port, version=__version__)
    # A mounted app's lifespan does not run by itself, and /mcp needs its session manager.
    async with _mcp_asgi.lifespan(app):
        yield
    await close_client()
    logger.info("steam_mcp_stopped")


_STEAM_TAURI = os.environ.get("STEAM_TAURI", "").lower() in ("1", "true", "yes")

app = FastAPI(title="Steam-MCP", version=__version__, lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:11021",
        "http://localhost:11021",
        "http://goliath:11021",
        "http://tauri.localhost",
        "https://tauri.localhost",
        "tauri://localhost",
    ],
    allow_origin_regex=r"https?://tauri\.localhost(:\d+)?" if _STEAM_TAURI else None,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
setup_webapp(app)
setup_request_log(app)
app.mount("/mcp", _mcp_asgi)


def main():
    from .transport import run_server

    run_server(mcp, "steam-mcp")


if __name__ == "__main__":
    main()
