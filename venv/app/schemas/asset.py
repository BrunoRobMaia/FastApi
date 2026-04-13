from pydantic import BaseModel
from datetime import datetime

class AssetCreate(BaseModel):
    symbol: str
    name: str

class AssetUpdate(BaseModel):
    symbol: str | None = None
    name: str | None = None

class AssetOut(BaseModel):
    id: int
    symbol: str
    name: str
    created_at: datetime

    class Config:
        from_attributes = True