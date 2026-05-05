from pydantic import BaseModel, Field
from typing import Optional

class SolutionBase(BaseModel):
    process_id: int = Field(..., example=1)
    recommendation: str = Field(..., example="Increase buffer stock by 10%")
    impact: Optional[str] = Field(None, example="Reduce delays by 15%")

class SolutionCreate(SolutionBase):
    pass

class Solution(SolutionBase):
    id: int

    class Config:
        orm_mode = True
