from fastapi import FastAPI
from app.database import engine, Base
from app.routers import auth, assets, quotes
from app.services.scheduler import start_scheduler

app = FastAPI(title="Desafio Fullstack")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    start_scheduler()

app.include_router(auth.router)
app.include_router(assets.router)
app.include_router(quotes.router)

@app.get("/")
async def root():
    return {"status": "ok"}