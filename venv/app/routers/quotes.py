from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.asset import Asset, PriceHistory
from app.services.brapi import get_quote, get_history
from app.routers.assets import get_current_user_id
from datetime import datetime

router = APIRouter(prefix="/quotes", tags=["Quotes"])

@router.get("/highlight")
async def highlight(db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.user_id == user_id))
    assets = result.scalars().all()
    if not assets:
        raise HTTPException(status_code=404, detail="Nenhum ativo cadastrado")

    best = None
    best_change = None

    for asset in assets:
        try:
            quote = await get_quote(asset.symbol)
            change = quote.get("regularMarketChangePercent", 0)
            if best_change is None or change > best_change:
                best_change = change
                best = {**quote, "id": asset.id, "name": asset.name}
        except Exception:
            continue

    if not best:
        raise HTTPException(status_code=500, detail="Erro ao buscar cotações")
    return best

@router.get("/{symbol}")
async def quote(symbol: str):
    try:
        return await get_quote(symbol)
    except Exception:
        raise HTTPException(status_code=502, detail="Erro ao buscar cotação na brapi")

@router.get("/{symbol}/history")
async def history(symbol: str, db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.symbol == symbol, Asset.user_id == user_id))
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Ativo não encontrado")

    try:
        data = await get_history(symbol)
        for entry in data:
            record = PriceHistory(
                asset_id=asset.id,
                price=entry.get("close", 0),
                recorded_at=datetime.utcfromtimestamp(entry["date"]) if "date" in entry else datetime.utcnow()
            )
            db.add(record)
        await db.commit()
    except Exception:
        pass

    hist_result = await db.execute(select(PriceHistory).where(PriceHistory.asset_id == asset.id).order_by(PriceHistory.recorded_at))
    return hist_result.scalars().all()