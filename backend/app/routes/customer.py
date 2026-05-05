from fastapi import APIRouter, HTTPException, Depends
from typing import List
from ..models.customer import Customer, CustomerCreate
from ..services.customer_service import CustomerService

router = APIRouter()

# In-memory store for demo purposes
CUSTOMERS_DB: List[Customer] = []

@router.post("/", response_model=Customer)
def create_customer(customer: CustomerCreate):
    new_id = len(CUSTOMERS_DB) + 1
    new_customer = Customer(id=new_id, **customer.dict())
    CUSTOMERS_DB.append(new_customer)
    return new_customer

@router.get("/", response_model=List[Customer])
def list_customers():
    return CUSTOMERS_DB

@router.get("/{customer_id}", response_model=Customer)
def get_customer(customer_id: int):
    for cust in CUSTOMERS_DB:
        if cust.id == customer_id:
            return cust
    raise HTTPException(status_code=404, detail="Customer not found")
