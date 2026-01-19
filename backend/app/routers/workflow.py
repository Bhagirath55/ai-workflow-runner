from fastapi import APIRouter
from backend.app.schemas.workflow import WorkflowRequest, WorkflowResponse
from backend.app.services.orchestrator import run_workflow

router = APIRouter()


@router.post("/run", response_model=WorkflowResponse)
async def run(req: WorkflowRequest):
    return await run_workflow(req.prompt)

