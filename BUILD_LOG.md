# Build log

## 0.3.3 - 2026-12-26

Windows installer and Claude Desktop bundle.

| Problem | Fix |
|---------|-----|
| `native/build.ps1` copied `.env` into the installer | Only `.env.example` is bundled |
| The smoke test used port 11999 and only checked that the exe was alive after 5 s, in stdio mode | Free port, `--http`, waits for 200 from `/health` and `/api/status`, stops the whole process tree |
| `uv run pyinstaller` | The project's own `.venv\Scripts\pyinstaller.exe` |
| `run_server.py` did not import `steam_mcp.server`, so the frozen exe had no HTTP app and no tools over stdio | Imports the server module |
| Skill and Prefab renderer files were missing from the exe | Added to the spec |
| Bundle without a dependency list | `mcpb/pyproject.toml` |
| Installed app shared port 11020 with the dev server | Own port 11338 |
