"""steam_publish portmanteau tool for Steamworks publishing."""

from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field

from ...services.publish import (
    generate_vdf,
    monetization_guide,
    publish_checklist,
    publish_status,
    upload_build,
    upload_prerelease,
    upload_release,
    validate_build,
)
from ..registry import TOOL_VERSION, mcp

PublishOp = Literal[
    "status",
    "checklist",
    "monetization",
    "validate_build",
    "generate_vdf",
    "upload_build",
    "upload_prerelease",
    "upload_release",
]


@mcp.tool(version=TOOL_VERSION)
async def steam_publish(
    operation: Annotated[PublishOp, Field(description="Publishing operation to run.")],
    app_id: Annotated[int, Field(description="Steam App ID for publishing operations.")] = 0,
    depot_id: Annotated[int, Field(description="Steam Depot ID for upload operations.")] = 0,
    build_dir: Annotated[str, Field(description="Path to build directory for upload.")] = "",
    dry_run: Annotated[bool, Field(description="Preview without uploading.")] = True,
    branch: Annotated[str, Field(description="Steam branch for generate_vdf and upload_build (e.g. beta).")] = "beta",
) -> dict[str, Any]:
    """Steamworks publishing pipeline: status checks, VDF generation, and SteamPipe upload orchestration."""
    if operation == "status":
        return await publish_status()
    if operation == "checklist":
        return publish_checklist(build_path=build_dir)
    if operation == "monetization":
        return monetization_guide()
    if operation == "validate_build":
        return await validate_build(build_dir)
    if operation == "generate_vdf":
        return await generate_vdf(branch=branch, content_root=build_dir, app_id=app_id, depot_id=depot_id)
    if operation == "upload_build":
        gen = await generate_vdf(branch=branch, content_root=build_dir, app_id=app_id, depot_id=depot_id)
        if not gen.get("success"):
            return gen
        return await upload_build(gen["app_build_vdf"], dry_run=dry_run)
    if operation == "upload_prerelease":
        return await upload_prerelease(build_dir, dry_run, app_id, depot_id)
    if operation == "upload_release":
        return await upload_release(build_dir, dry_run, app_id, depot_id)
    return {"success": False, "message": f"Unknown operation: {operation}", "data": None}
