from fastapi import APIRouter, HTTPException
from services.metrics import get_metrics


router = APIRouter() 

@router.get("/health", status_code=200)
def get_metrics_service():
    try:
        system_status = get_metrics()
        return system_status
    except:
        raise HTTPException(status_code=500 , detail="Not Works here!!!!!")

