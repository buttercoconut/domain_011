from fastapi import APIRouter, HTTPException
from typing import List
from ..models.logistics_process import LogisticsProcess, LogisticsProcessCreate

router = APIRouter()

PROCESSES_DB: List[LogisticsProcess] = []

@router.post("/", response_model=LogisticsProcess)
def create_process(process: LogisticsProcessCreate):
    new_id = len(PROCESSES_DB) + 1
    new_process = LogisticsProcess(id=new_id, **process.dict())
    PROCESSES_DB.append(new_process)
    return new_process

@router.get("/", response_model=List[LogisticsProcess])
def list_processes():
    return PROCESSES_DB

@router.get("/{process_id}", response_model=LogisticsProcess)
def get_process(process_id: int):
    for proc in PROCESSES_DB:
        if proc.id == process_id:
            return proc
    raise HTTPException(status_code=404, detail="Process not found")
