# main.py
from fastapi import FastAPI
from .api.routes.routes import router as energy_router

app = FastAPI(title="Energy Monitoring API")
app.include_router(energy_router)
