# NetPulse

NetPulse is a modular FastAPI network-monitoring API with an in-memory baseline and optional MongoDB persistence.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Set `REPOSITORY_TYPE=memory` for isolated in-memory execution. The default `mongo` mode requires MongoDB at `MONGODB_URI`.

## Run

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Test

```bash
python -m pytest -q
```

## MongoDB initialization

```bash
python -c "from app.db.mongo import get_db; from app.db.collections import ensure_indexes; db = get_db(); db.command('ping'); ensure_indexes(db); print(db.list_collection_names(), db.devices.index_information())"
```

The route layer translates service exceptions to HTTP 409 and 404. The service owns business rules and emits offline-transition alerts through `app/events.py`. Repositories own storage: `InMemoryDeviceRepository` is used by tests and memory mode, while `MongoDeviceRepository` persists devices and alerts and exposes the same contract.
