"""Tests for Steamworks publish helpers."""

from __future__ import annotations

from pathlib import Path

from steam_mcp.services.publish import checklist, vdf


def test_publish_checklist_missing_env(monkeypatch):
    monkeypatch.delenv("STEAM_APP_ID", raising=False)
    monkeypatch.delenv("STEAM_DEPOT_ID", raising=False)
    result = checklist.publish_checklist()
    assert result["success"] is True
    assert result["ready_for_upload"] is False


def test_generate_vdf_writes_files(tmp_path, monkeypatch):
    monkeypatch.setenv("STEAM_APP_ID", "480")
    monkeypatch.setenv("STEAM_DEPOT_ID", "481")
    monkeypatch.setenv("FLEET_EXCHANGE_ROOT", str(tmp_path))
    content = tmp_path / "steam-builds" / "480" / "content"
    content.mkdir(parents=True)
    (content / "game.exe").write_bytes(b"exe")

    result = vdf.generate_build_vdfs(branch="beta", desc="test build")
    assert result["success"] is True
    assert Path(result["app_build_vdf"]).is_file()
    assert Path(result["depot_build_vdf"]).is_file()
    text = Path(result["app_build_vdf"]).read_text(encoding="utf-8")
    assert '"appid" "480"' in text
    assert '"setlive" "beta"' in text


def test_monetization_guide():
    guide = checklist.monetization_guide()
    assert guide["success"] is True
    assert any(t["id"] == "revenue_share" for t in guide["topics"])


async def test_publish_tool_passes_its_arguments(tmp_path, monkeypatch):
    from steam_mcp.mcp.tools.publish_tool import steam_publish

    monkeypatch.setenv("FLEET_EXCHANGE_ROOT", str(tmp_path))
    for name in ("STEAMCMD_PATH", "STEAM_APP_ID", "STEAM_DEPOT_ID"):
        monkeypatch.delenv(name, raising=False)
    game = tmp_path / "game"
    game.mkdir()
    (game / "game.exe").write_bytes(b"exe")

    args = {"app_id": 480, "depot_id": 481, "build_dir": str(game)}
    result = await steam_publish("generate_vdf", branch="beta", **args)
    assert result["success"] is True
    assert (result["app_id"], result["depot_id"], result["branch"]) == (480, 481, "beta")

    upload = await steam_publish("upload_build", **args)
    assert upload == {"success": False, "error": "STEAMCMD_PATH not configured or missing"}
    for operation in ("upload_prerelease", "upload_release"):
        result = await steam_publish(operation, **args)
        assert result["vdf"]["app_id"] == 480
        assert result["upload"] == upload
    assert (await steam_publish("monetization"))["success"] is True
