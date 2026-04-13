from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.asset import Asset
from app.schemas.asset import AssetCreate, AssetUpdate, AssetOut
from app.core.security import decode_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/assets", tags=["Assets"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user_id(token: str = Depends(oauth2_scheme)) -> int:
    try:
        payload = decode_token(token)
        return int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido")

@router.post("", response_model=AssetOut)
async def create_asset(data: AssetCreate, db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    asset = Asset(**data.model_dump(), user_id=user_id)
    db.add(asset)
    await db.commit()
    await db.refresh(asset)
    return asset

@router.get("", response_model=list[AssetOut])
async def list_assets(db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.user_id == user_id))
    return result.scalars().all()

@router.get("/{id}", response_model=AssetOut)
async def get_asset(id: int, db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.id == id, Asset.user_id == user_id))
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Ativo não encontrado")
    return asset

@router.put("/{id}", response_model=AssetOut)
async def update_asset(id: int, data: AssetUpdate, db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.id == id, Asset.user_id == user_id))
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Ativo não encontrado")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(asset, key, value)
    await db.commit()
    await db.refresh(asset)
    return asset

@router.delete("/{id}")
async def delete_asset(id: int, db: AsyncSession = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    result = await db.execute(select(Asset).where(Asset.id == id, Asset.user_id == user_id))
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Ativo não encontrado")
    await db.delete(asset)
    await db.commit()
    return {"detail": "Deletado com sucesso"}