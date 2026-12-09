
from fastapi import FastAPI, status, HTTPException, Body, Query, Depends
from fastapi.responses import JSONResponse
from schemas import CostResponseSchema, CostCreateSchema, CostUpdateSchema
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Cost

app = FastAPI()



@app.get("/")
def root():
    return JSONResponse(
        content={"message": "welcome to Cost Manager!"},
        status_code=status.HTTP_200_OK
    )


@app.post(
        "/costs",
        response_model=CostResponseSchema,
        status_code=status.HTTP_201_CREATED)

def add_cost(
    cost:CostCreateSchema,
    db : Session = Depends(get_db)):
    
    new_cost = Cost(
        description =cost.description,
        amount =cost.amount
    )
    db.add(new_cost)
    db.commit()
    db.refresh(new_cost)
    return new_cost

@app.get("/costs",
        response_model=List[CostResponseSchema],
        status_code=status.HTTP_200_OK)

def retriev_costs_list(search : Optional[str] = Query(
    default=None,
    description=" Enter a keyword to filter costs by description",
    alias="search",
    max_length= 50),
    db : Session = Depends(get_db)
    ):

    statement = select(Cost)

    
    if search:
        statement = statement.where(Cost.description.ilike(f"%{search}%"))
        
    costs = db.scalars(statement).all()

    return costs
    

@app.get("/costs/{cost_id}",
         response_model= CostResponseSchema,
         status_code=status.HTTP_200_OK)

def fetch_detailed_id(cost_id: int, db : Session = Depends(get_db)):
    cost = db.get(Cost,cost_id)

    if cost is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cost not found"
    )
    return cost

@app.put("/costs/{cost_id}",
          response_model= CostResponseSchema,
          status_code=status.HTTP_200_OK)

def update_detailed_cost(
        cost_id: int,
        cost : CostUpdateSchema,
        db : Session = Depends(get_db)
):
    db_cost = db.get(Cost, cost_id)

    if db_cost is  None:
        
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cost not found"
    )

    db_cost.description = cost.description
    db_cost.amount = cost.amount

    db.commit()
    db.refresh(db_cost)
    return db_cost


@app.delete("/costs/{cost_id}", status_code=status.HTTP_200_OK)

def delete_detailed_cost(cost_id: int, db:Session = Depends(get_db)):

    db_cost = db.get(Cost, cost_id)

    if cost_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="object not found"
    )

    db.delete(db_cost)
    db.commit()

    return{
        "detail": "Cost record deleted successfully"
    }