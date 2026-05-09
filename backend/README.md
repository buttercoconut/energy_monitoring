# backend/README.md
# Energy Monitoring Backend

This backend is built with FastAPI and PostgreSQL. It stores meter readings and provides endpoints for data ingestion and retrieval.

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python -m alembic upgrade head

# Start server
uvicorn app.main:app --reload
```
