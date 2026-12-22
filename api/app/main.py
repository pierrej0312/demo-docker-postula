from fastapi import FastAPI

from app.sante.router import router as sante_router

app = FastAPI()
app.include_router(sante_router)
