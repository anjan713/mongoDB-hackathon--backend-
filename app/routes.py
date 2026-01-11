from fastapi import APIRouter, HTTPException, Body
from typing import List
from app.database import get_database
from app.models import Run, Step, Artifact, ChatRequest
from bson import ObjectId

router = APIRouter()

def get_collection(collection_name):
    db = get_database()
    if db is None:
        raise HTTPException(status_code=500, detail="Database not connected")
    return db[collection_name]

@router.get("/runs", response_model=List[Run])
def get_runs():
    collection = get_collection("runs")
    runs = list(collection.find())
    return [Run(**run, id=str(run["_id"])) for run in runs]

@router.get("/runs/{run_id}", response_model=Run)
def get_run(run_id: str):
    collection = get_collection("runs")
    try:
        run = collection.find_one({"_id": ObjectId(run_id)})
    except Exception:
         raise HTTPException(status_code=400, detail="Invalid Run ID format")
         
    if run:
        return Run(**run, id=str(run["_id"]))
    raise HTTPException(status_code=404, detail="Run not found")

@router.get("/runs/{run_id}/steps", response_model=List[Step])
def get_run_steps(run_id: str):
    collection = get_collection("steps")
    steps = list(collection.find({"run_id": run_id}))
    return [Step(**step, id=str(step["_id"])) for step in steps]

@router.get("/steps/{step_id}", response_model=Step)
def get_step(step_id: str):
    collection = get_collection("steps")
    try:
        step = collection.find_one({"_id": ObjectId(step_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid Step ID format")
        
    if step:
        return Step(**step, id=str(step["_id"]))
    raise HTTPException(status_code=404, detail="Step not found")

@router.get("/artifacts/{artifact_id}", response_model=Artifact)
def get_artifact(artifact_id: str):
    collection = get_collection("artifacts")
    try:
        artifact = collection.find_one({"_id": ObjectId(artifact_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid Artifact ID format")
        
    if artifact:
        return Artifact(**artifact, id=str(artifact["_id"]))
    raise HTTPException(status_code=404, detail="Artifact not found")

@router.post("/chat")
def chat(request: ChatRequest):
    # This is a stub for now. Real implementation would involve an LLM or logic.
    return {
        "response": f"Echo: You asked '{request.question}' for run {request.run_id}",
        "run_id": request.run_id
    }



#testing