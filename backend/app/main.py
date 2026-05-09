# main.py
from fastapi import FastAPI
from .api.routes.energy_routes import router as energy_router

app = FastAPI(title="Energy Monitoring API")
app.include_router(energy_router)

# For future: include auth, user routes, etc.
