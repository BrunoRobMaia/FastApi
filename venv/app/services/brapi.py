import httpx
from app.core.config import settings

BASE_URL = "https://brapi.dev/api"

async def get_quote(symbol: str) -> dict:
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/quote/{symbol}", params={"token": settings.BRAPI_TOKEN})
        r.raise_for_status()
        return r.json()["results"][0]

async def get_history(symbol: str) -> list:
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/quote/{symbol}", params={
            "token": settings.BRAPI_TOKEN,
            "range": "1mo",
            "interval": "1d"
        })
        r.raise_for_status()
        data = r.json()["results"][0]
        return data.get("historicalDataPrice", [])