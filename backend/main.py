from fastapi import FastAPI
from app.api.routes.energy_routes import router as energy_router
from app.api.routes.user_routes import router as user_router

app = FastAPI(title="Energy Monitoring API")

app.include_router(energy_router, prefix="/api/energy", tags=["energy"])
app.include_router(user_router, prefix="/api/user", tags=["user"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
