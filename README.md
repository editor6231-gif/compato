# BiteWise — Food Discovery & Price Comparison Platform

A runnable FastAPI demo for a transparent food price comparison platform.

## Local setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m scripts.seed_db
python -m uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000

## Automated test

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Demo account:
- demo@bitewise.local / DemoUser@2026
