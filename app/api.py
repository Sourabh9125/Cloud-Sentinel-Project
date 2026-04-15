from fastapi import FastAPI
from routes import metrics_routers
from routes import aws_s3_routes
from routes import aws_rds_routes
from routes import aws_cost_routes


app = FastAPI(
    title="Cloud-Sentinel",
    description="A FastAPI service to monitor AWS resources (S3, RDS) and track cloud costs and metrics.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redocs"
)

@app.get("/")
def hello():
    """
    this is the docs for this 
    project please read this docs 
    """
    return {"Message": "Testing please ignore"}

app.include_router(metrics_routers.router)
app.include_router(aws_s3_routes.router, prefix="/aws")
app.include_router(aws_rds_routes.router, prefix="/aws")
app.include_router(aws_cost_routes.router, prefix="/aws")