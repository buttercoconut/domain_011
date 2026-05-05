from fastapi import APIRouter, HTTPException
from typing import List
from ..models.solution import Solution, SolutionCreate
from ..services.solution_service import SolutionService

router = APIRouter()

SOLUTIONS_DB: List[Solution] = []

@router.post("/", response_model=Solution)
def create_solution(sol: SolutionCreate):
    new_id = len(SOLUTIONS_DB) + 1
    new_sol = Solution(id=new_id, **sol.dict())
    SOLUTIONS_DB.append(new_sol)
    return new_sol

@router.get("/", response_model=List[Solution])
def list_solutions():
    return SOLUTIONS_DB

@router.get("/process/{process_id}", response_model=List[Solution])
def get_solutions_by_process(process_id: int):
    return [s for s in SOLUTIONS_DB if s.process_id == process_id]

@router.get("/process/{process_id}/recommend", response_model=Solution)
def recommend_solution(process_id: int):
    service = SolutionService()
    points = [dp for dp in service.get_data_points(process_id)]
    if not points:
        raise HTTPException(status_code=404, detail="No data points for this process")
    recommendation = service.generate_recommendation(points)
    sol = SolutionCreate(process_id=process_id, recommendation=recommendation)
    return create_solution(sol)
