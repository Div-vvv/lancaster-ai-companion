from pydantic import BaseModel
from typing import Optional

class StudyFeatureRequest(BaseModel):
    programme: str
    workload: str
    mood: Optional[str] = None

class StudyPlanResponse(BaseModel):
    plan: str

class ErrorResponse(BaseModel):
    detail: str
    type: str = "error"
