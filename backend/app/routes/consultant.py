from fastapi import APIRouter, HTTPException
from typing import List
from ..models.consultant import Consultant, ConsultantCreate

router = APIRouter()

CONSULTANTS_DB: List[Consultant] = []

@router.post("/", response_model=Consultant)
def create_consultant(consultant: ConsultantCreate):
    new_id = len(CONSULTANTS_DB) + 1
    new_consultant = Consultant(id=new_id, **consultant.dict())
    CONSULTANTS_DB.append(new_consultant)
    return new_consultant

@router.get("/", response_model=List[Consultant])
def list_consultants():
    return CONSULTANTS_DB

@router.get("/{consultant_id}", response_model=Consultant)
def get_consultant(consultant_id: int):
    for cons in CONSULTANTS_DB:
        if cons.id == consultant_id:
            return cons
    raise HTTPException(status_code=404, detail="Consultant not found")
