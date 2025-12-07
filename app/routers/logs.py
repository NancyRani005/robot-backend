from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import RobotLog, Robot
from schemas import LogCreate, LogResponse

router = APIRouter(prefix="/logs", tags=["logs"])

@router.post("/", response_model=LogResponse, status_code=status.HTTP_201_CREATED)
def create_log(log: LogCreate, db: Session = Depends(get_db)):
    """Create a new activity log for a robot"""
    # Verify robot exists
    robot = db.query(Robot).filter(Robot.id == log.robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Robot with ID '{log.robot_id}' not found"
        )
    
    # Create log entry
    db_log = RobotLog(**log.dict())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    
    return db_log

@router.get("/", response_model=List[LogResponse])
def get_all_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all robot logs"""
    logs = db.query(RobotLog).order_by(RobotLog.timestamp.desc()).offset(skip).limit(limit).all()
    return logs

@router.get("/robot/{robot_id}", response_model=List[LogResponse])
def get_robot_logs(robot_id: str, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get logs for a specific robot"""
    # Verify robot exists
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Robot with ID '{robot_id}' not found"
        )
    
    logs = db.query(RobotLog).filter(
        RobotLog.robot_id == robot_id
    ).order_by(RobotLog.timestamp.desc()).offset(skip).limit(limit).all()
    
    return logs

@router.get("/{log_id}", response_model=LogResponse)
def get_log(log_id: int, db: Session = Depends(get_db)):
    """Get a specific log by ID"""
    log = db.query(RobotLog).filter(RobotLog.id == log_id).first()
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Log with ID '{log_id}' not found"
        )
    return log

