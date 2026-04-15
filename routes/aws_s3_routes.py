from fastapi import APIRouter,HTTPException
from services.aws_s3 import get_s3_info

router = APIRouter()

@router.get("/s3",status_code=200)
def get_s3():
    try:
        s3 = get_s3_info()

        return s3
    except:
        raise HTTPException(status_code=504,detail="Not working")

