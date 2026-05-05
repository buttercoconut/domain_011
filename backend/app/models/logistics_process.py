from pydantic import BaseModel, Field
from typing import Optional

class LogisticsProcessBase(BaseModel):
    name: str = Field(..., example="Inbound Logistics")
    description: Optional[str] = Field(None, example="Handling inbound shipments")

class LogisticsProcessCreate(LogisticsProcessBase):
    pass

class LogisticsProcess(LogisticsProcessBase):
    id: int

    class Config:
        orm_mode = True
