from fastapi import APIRouter, HTTPException
from services.aws_cost_finder import cost_finder

router = APIRouter()

@router.get("/cost", status_code=200)
def aws_cost():
    try:
        cost = cost_finder()
        return cost
    except:
        raise HTTPException(status_code=500, detail="ERROR")