from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from database import engine, get_db
from models import Base
from routers import robots, logs
from schemas import VisionResult
import uvicorn

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Robot Management API",
    description="REST API for managing robots, their status, and activity logs",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(robots.router)
app.include_router(logs.router)

# Root endpoint
@app.get("/", tags=["root"])
def root():
    """Root endpoint with API information"""
    return {
        "message": "Robot Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "robots": "/robots",
            "logs": "/logs",
            "robot_status": "/robots/status/{robot_id}",
            "vision_results": "/vision/results"
        }
    }

# Vision results endpoint (bonus)
@app.post("/vision/results", tags=["vision"])
def store_vision_results(vision_result: VisionResult):
    """Store vision processing results for a robot"""
    from database import SessionLocal
    from models import Robot, RobotLog
    
    db = SessionLocal()
    try:
        # Verify robot exists
        robot = db.query(Robot).filter(Robot.id == vision_result.robot_id).first()
        if not robot:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Robot with ID '{vision_result.robot_id}' not found"
            )
        
        # Create log entry for vision results
        log = RobotLog(
            robot_id=vision_result.robot_id,
            activity_type="vision_result",
            message=f"Vision processing completed: {vision_result.result_data}"
        )
        db.add(log)
        db.commit()
        db.refresh(log)
        
        return {
            "message": "Vision results stored successfully",
            "robot_id": vision_result.robot_id,
            "log_id": log.id,
            "result_data": vision_result.result_data
        }
    finally:
        db.close()

# Global exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "status_code": exc.status_code
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler"""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "status_code": 500
        }
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

