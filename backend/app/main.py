from fastapi import FastAPI
from .routes import customer, consultant, logistics_process, data_point, solution

app = FastAPI(title="Logistics Consulting API")

app.include_router(customer.router, prefix="/customers", tags=["customers"])
app.include_router(consultant.router, prefix="/consultants", tags=["consultants"])
app.include_router(logistics_process.router, prefix="/processes", tags=["processes"])
app.include_router(data_point.router, prefix="/datapoints", tags=["data_points"])
app.include_router(solution.router, prefix="/solutions", tags=["solutions"])

# Health endpoint
@app.get("/health")
async def health():
    return {"status": "ok"}
