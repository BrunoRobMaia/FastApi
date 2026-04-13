from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select
from app.database import AsyncSessionLocal
from app.models.asset import Asset, PriceHistory
from app.services.brapi import get_quote
from datetime import datetime

scheduler = AsyncIOScheduler()

async def update_prices():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Asset))
        assets = result.scalars().all()
        for asset in assets:
            try:
                quote = await get_quote(asset.symbol)
                record = PriceHistory(
                    asset_id=asset.id,
                    price=quote.get("regularMarketPrice", 0),
                    recorded_at=datetime.utcnow()
                )
                db.add(record)
            except Exception:
                continue
        await db.commit()

def start_scheduler():
    scheduler.add_job(update_prices, "interval", minutes=30)
    scheduler.start()