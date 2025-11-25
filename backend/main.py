from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
import os

from council import RedTeamCouncil
from techniques import TechniqueRegistry

app = FastAPI(title="Red Team Council API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
        "http://localhost:5177",
        "http://localhost:5178",
        "http://localhost:5179",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

council = RedTeamCouncil()

class AnalyzeRequest(BaseModel):
    thesis: str
    context: Optional[str] = ""
    techniques: Optional[List[str]] = None

class TechniqueResponse(BaseModel):
    id: str
    name: str
    description: str
    category: str

@app.get("/api/techniques", response_model=List[TechniqueResponse])
async def get_techniques():
    techniques = TechniqueRegistry.get_all().values()
    return [
        TechniqueResponse(
            id=t.id, 
            name=t.name, 
            description=t.description,
            category=t.category
        )
        for t in techniques
    ]

@app.post("/api/analyze")
async def analyze_thesis(request: AnalyzeRequest):
    try:
        result = await council.run_session(
            thesis=request.thesis,
            context=request.context,
            selected_techniques=request.techniques
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
