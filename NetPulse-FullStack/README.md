# NetPulse Full-Stack

Monorepo containing the FastAPI backend and React + Vite frontend.

## Run locally

Terminal 1:
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
REPOSITORY_TYPE=memory uvicorn app.main:app --reload
```

Terminal 2:
```bash
cd frontend
npm install
npm run dev
```

- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs
