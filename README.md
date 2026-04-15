# Cloud-Sentinel Project
## A FastAPI service to monitor AWS resources (S3, RDS) and track cloud costs and metrics.

## Tech Stack
- Python3.14
- FastApi
- Uvicorn
- AWS Boto3
- psutil
- request

markdown
## API Endpoints
- `GET /` - Health check
- `GET /docs` - Swagger UI
- `GET /redocs` - ReDoc UI
- `GET /metrics` - System metrics (CPU, memory, disk)
- `GET /aws/s3` - List S3 buckets
- `GET /aws/rds` - List RDS instances
- `GET /aws/cost` - AWS cost summary

## Prerequisites
- Python installed
- AWS configure

## How to use
- git clone <https://github.com/Sourabh9125/Cloud-Sentinel-Project.git>
- python3.14 -m venv .env            (Create a virtual environment)
- pip install -r requirement.txt     (Install all the required libraries)
- python main.py                     (Simply run the main.py)
