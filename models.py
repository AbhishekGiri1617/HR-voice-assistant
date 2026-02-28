from pydantic import BaseModel, Field
from typing import List

class SkillRating(BaseModel):
    skill: str
    rating: int = Field(..., ge=1, le=5)

class Candidate(BaseModel):
    name: str
    phone: str
    skills: List[SkillRating]
    experience_years: float
    communication_score: int = Field(..., ge=1, le=10)
    technical_score: int = Field(..., ge=1, le=10)
    overall_score: float
    summary: str