from pydantic import BaseModel, Field
from typing import Optional

class DataPointBase(BaseModel):
    process_id: int = Field(..., example=1)
    timestamp: str = Field(..., example="2024-05-01T12:00:00Z")
    metric: str = Field(..., example="delivery_time")
    value: float = Field(..., example=12.5)

class DataPointCreate(DataPointBase):
    pass

class DataPoint(DataPointBase):
    id: int

    class Config:
        orm_mode = True
