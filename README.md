# FastAPI Todo Project

A simple FastAPI application for managing todos with CRUD operations.

## Requirements

- Python 3.10+ (your project uses Python 3.14)
- FastAPI
- Uvicorn
- SQLAlchemy

## Setup

1. Create a virtual environment:

```powershell
python -m venv .env
```

2. Activate the environment:

```powershell
.\.env\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install fastapi uvicorn sqlalchemy
```

## Run the app

```powershell
uvicorn main:app --reload
```

Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Files

- `main.py` - FastAPI application entrypoint
- `database.py` - SQLAlchemy database setup
- `models.py` - Data models
- `crud.py` - CRUD operation helpers

## Notes

If you add a `requirements.txt` file later, you can install dependencies with:

```powershell
pip install -r requirements.txt
```

https://www.youtube.com/watch?v=ccCBdOaDb1w&list=PLtjl3y2jZEeX_FEOtwAyL4W64tnrrbRNd&index=1
46:46
