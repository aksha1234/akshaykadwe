from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn

app = FastAPI(title="RAG Pipeline Composer")

class Component(BaseModel):
    name: str
    type: str
    config: Dict[str, Any]
    connections: List[str]

class Pipeline(BaseModel):
    name: str
    description: Optional[str] = None
    components: List[Component]
    metadata: Optional[Dict[str, Any]] = None

# In-memory storage for pipelines
pipelines: Dict[str, Pipeline] = {}

@app.post("/pipelines/", response_model=Pipeline)
async def create_pipeline(pipeline: Pipeline):
    """Create a new RAG pipeline"""
    if pipeline.name in pipelines:
        raise HTTPException(status_code=400, detail="Pipeline with this name already exists")
    pipelines[pipeline.name] = pipeline
    return pipeline

@app.get("/pipelines/", response_model=List[Pipeline])
async def list_pipelines():
    """List all available pipelines"""
    return list(pipelines.values())

@app.get("/pipelines/{pipeline_name}", response_model=Pipeline)
async def get_pipeline(pipeline_name: str):
    """Get a specific pipeline by name"""
    if pipeline_name not in pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return pipelines[pipeline_name]

@app.put("/pipelines/{pipeline_name}", response_model=Pipeline)
async def update_pipeline(pipeline_name: str, pipeline: Pipeline):
    """Update an existing pipeline"""
    if pipeline_name not in pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    pipelines[pipeline_name] = pipeline
    return pipeline

@app.delete("/pipelines/{pipeline_name}")
async def delete_pipeline(pipeline_name: str):
    """Delete a pipeline"""
    if pipeline_name not in pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    del pipelines[pipeline_name]
    return {"message": f"Pipeline {pipeline_name} deleted successfully"}

@app.post("/pipelines/{pipeline_name}/validate")
async def validate_pipeline(pipeline_name: str):
    """Validate a pipeline's configuration and connections"""
    if pipeline_name not in pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    
    pipeline = pipelines[pipeline_name]
    validation_results = {
        "is_valid": True,
        "errors": [],
        "warnings": []
    }
    
    # Add validation logic here
    # For example:
    # - Check if all required components are present
    # - Validate component configurations
    # - Check if connections are valid
    # - Verify dependencies between components
    
    return validation_results

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 