from fastapi import APIRouter, HTTPException
from typing import List
from ..models.data_point import DataPoint, DataPointCreate
from ..services.data_analysis_service import DataAnalysisService

router = APIRouter()

DATA_POINTS_DB: List[DataPoint] = []

@router.post("/", response_model=DataPoint)
def create_data_point(dp: DataPointCreate):
    new_id = len(DATA_POINTS_DB) + 1
    new_dp = DataPoint(id=new_id, **dp.dict())
    DATA_POINTS_DB.append(new_dp)
    return new_dp

@router.get("/", response_model=List[DataPoint])
def list_data_points():
    return DATA_POINTS_DB

@router.get("/process/{process_id}", response_model=List[DataPoint])
def get_data_points_by_process(process_id: int):
    return [dp for dp in DATA_POINTS_DB if dp.process_id == process_id]

@router.get("/process/{process_id}/analysis", response_model=dict)
def analyze_process(process_id: int):
    service = DataAnalysisService()
    points = [dp for dp in DATA_POINTS_DB if dp.process_id == process_id]
    if not points:
        raise HTTPException(status_code=404, detail="No data points for this process")
    return service.analyze(points)
