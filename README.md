# FlowPilot — Automation Platform

FlowPilot is an early-stage, open-source workflow automation API built with Python and FastAPI.

## Features
- Health-check endpoint
- Create and list workflows
- Retrieve a workflow by ID
- Run workflows with supported actions
- Minimal in-memory storage for this MVP

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn flowpilot.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## API
- `GET /health`
- `GET /workflows`
- `POST /workflows`
- `GET /workflows/{workflow_id}`
- `POST /workflows/{workflow_id}/run`

Currently, workflow execution supports the `log` action.

## Tests

```bash
pytest
```

## Project status
This is an MVP under development. Data is stored in memory and is lost when the application restarts. It is not intended for production use yet.

## License
MIT
