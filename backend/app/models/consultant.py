from pydantic import BaseModel, Field
from typing import Optional

class ConsultantBase(BaseModel):
    name: str = Field(..., example="John Doe")
    expertise: str = Field(..., example="Warehouse Optimization")

class ConsultantCreate(ConsultantBase):
    pass

class Consultant(ConsultantBase):
    id: int

    class Config:
        orm_mode = True
