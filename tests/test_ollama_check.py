import asyncio
import time

import httpx

from steam_mcp.ai import ollama_available


async def test_a_silent_ollama_address_does_not_hold_up_the_status(monkeypatch):
    """The dashboard gives the status five seconds, then it shows "Offline"."""

    async def never(self, url):
        await asyncio.sleep(30)

    monkeypatch.setattr(httpx.AsyncClient, "get", never)
    start = time.perf_counter()
    assert await ollama_available() is False
    assert time.perf_counter() - start < 3


async def test_one_answering_address_is_enough(monkeypatch):
    async def get(self, url):
        if "localhost" not in url:
            raise httpx.ConnectError("refused")
        return httpx.Response(200)

    monkeypatch.setattr(httpx.AsyncClient, "get", get)
    assert await ollama_available() is True
