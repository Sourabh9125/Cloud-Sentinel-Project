from fastapi import APIRouter, HTTPException
from services.aws_rds import rds_status


router = APIRouter()

@router.get("/rds", status_code=200)
def aws_rds_routes():
    try:
        rds = rds_status()

        return rds
    except:
        raise HTTPException(status_code=500, detail="Running Rds db cluster")

