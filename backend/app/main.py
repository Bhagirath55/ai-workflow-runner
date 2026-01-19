from fastapi import FastAPI
from backend.app.routers.workflow import router as workflow_router

app = FastAPI(
    title="AI Workflow Orchestrator",
    version="1.0.0"
)

app.include_router(workflow_router, prefix="/api/workflow")
