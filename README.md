# Enhancing Field Hockey Strategies with Predictive Modeling

This repository contains a full-stack application implementing a pipeline for
ingesting environmental data, classifying court surfaces from images, and
producing predictive strategy recommendations.

Structure:
- `client/` - React + TypeScript frontend (Tailwind CSS ready)
- `server/` - FastAPI backend with service/router separation
- `docs/architecture.md` - High-level architecture and API endpoints
- `.cursor/rules/core.mdc` - Core project rules (coding standards, data flow, commit style)

Setup

1) Server

```bash
python -m pip install -r server/requirements.txt
python -m uvicorn server.app.main:app --reload --host 0.0.0.0 --port 8000
```

2) Client

```bash
cd client
npm install
npm start
```

API Endpoints

- POST `/api/v1/data/ingest`  — Ingest environmental data (temperature, humidity, etc.)
- POST `/api/v1/surface/classify` — Upload an image file and return the classified surface type
- POST `/api/v1/predict/strategy` — Produce a strategy prediction using environmental and surface data

