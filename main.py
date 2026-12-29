"""FastAPI application for the FlowPilot MVP."""

from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="FlowPilot API",
    description="A lightweight workflow automation API.",
    version="0.1.0",
)


class Action(BaseModel):
    type: str = Field(..., description="Action type. Currently supports 'log'.")
    message: str = ""


class WorkflowCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    actions: list[Action] = Field(default_factory=list)


class Workflow(WorkflowCreate):
    id: str


workflows: dict[str, Workflow] = {}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/workflows", response_model=Workflow, status_code=201)
def create_workflow(payload: WorkflowCreate) -> Workflow:
    workflow = Workflow(id=str(uuid4()), **payload.model_dump())
    workflows[workflow.id] = workflow
    return workflow


@app.get("/workflows", response_model=list[Workflow])
def list_workflows() -> list[Workflow]:
    return list(workflows.values())


@app.get("/workflows/{workflow_id}", response_model=Workflow)
def get_workflow(workflow_id: str) -> Workflow:
    workflow = workflows.get(workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow


@app.post("/workflows/{workflow_id}/run")
def run_workflow(workflow_id: str) -> dict[str, object]:
    workflow = workflows.get(workflow_id)
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")

    results: list[dict[str, str]] = []
    for action in workflow.actions:
        if action.type == "log":
            results.append({"status": "ok", "message": action.message})
        else:
            results.append(
                {"status": "skipped", "message": f"Unsupported action: {action.type}"}
            )

    return {"workflow_id": workflow.id, "results": results}
