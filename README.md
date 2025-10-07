# Field Hockey Predictive Strategies

This repository contains a full-stack scaffold for the Field Hockey Predictive Strategies project.

Structure:
- `client/` - React + TypeScript frontend (Tailwind CSS ready)
- `server/` - FastAPI backend with service/router separation
- `docs/architecture.md` - High-level architecture and API endpoints
- `.cursor/rules/core.mdc` - Core project rules (coding standards, data flow, commit style)

Running locally

Server:

```bash
python -m uvicorn server.app.main:app --reload
```

Client:

```bash
cd client
npm install
npm start
```
