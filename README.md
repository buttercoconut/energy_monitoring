# README.md
# Energy Monitoring System

## Overview
This project provides a full-stack solution for monitoring energy consumption. The backend is built with FastAPI and PostgreSQL, while the frontend uses React and Vite.

## Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **Key Features**: CRUD for readings, hourly forecasting using ARIMA
- **Docker**: `backend/Dockerfile`

## Frontend
- **Framework**: React (Vite)
- **API Proxy**: `/api` routes to FastAPI
- **Docker**: `frontend/Dockerfile`

## Running Locally
```bash
# Backend
cd backend
docker build -t energy-backend .
docker run -p 8000:8000 energy-backend

# Frontend
cd frontend
docker build -t energy-frontend .
docker run -p 3000:3000 energy-frontend
```

## API Endpoints
- `POST /energy/readings` – Create a new reading
- `GET /energy/readings` – Retrieve readings
- `GET /energy/predict` – Forecast next hour

## License
MIT
