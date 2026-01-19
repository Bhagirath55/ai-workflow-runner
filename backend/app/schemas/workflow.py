from pydantic import BaseModel
from typing import Dict


class WorkflowRequest(BaseModel):
    prompt: str


class WorkflowResponse(BaseModel):
    final_output: str
    execution: Dict[str, str]
