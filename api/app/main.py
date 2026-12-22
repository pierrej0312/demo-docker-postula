from fastapi import FastAPI

from app.profils.router import router as profils_router
from app.sante.router import router as sante_router

app = FastAPI()
app.include_router(sante_router)
app.include_router(profils_router)
