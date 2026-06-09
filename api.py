from fastapi import FastAPI
from pydantic import BaseModel

from orchestrator.workflow import run_workflow

app = FastAPI(
    title="AI Software Development Team",
    version="1.0"
)

class RequirementRequest(BaseModel):
    requirement: str

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/generate")
def generate(req: RequirementRequest):
    return run_workflow(req.requirement)
