from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import Robot, RobotLog
from schemas import RobotCreate, RobotUpdate, RobotResponse, LogCreate

router = APIRouter(prefix="/robots", tags=["robots"])

@router.post("/", response_model=RobotResponse, status_code=status.HTTP_201_CREATED)
def create_robot(robot: RobotCreate, db: Session = Depends(get_db)):
    """Register a new robot"""
    # Check if robot already exists
    db_robot = db.query(Robot).filter(Robot.id == robot.id).first()
    if db_robot:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Robot with ID '{robot.id}' already exists"
        )
    
    # Create new robot
    db_robot = Robot(**robot.dict())
    db.add(db_robot)
    db.commit()
    db.refresh(db_robot)
    
    # Create initial log entry
    log = RobotLog(
        robot_id=robot.id,
        activity_type="registration",
        message=f"Robot '{robot.name}' registered successfully"
    )
    db.add(log)
    db.commit()
    
    return db_robot

@router.get("/", response_model=List[RobotResponse])
def get_all_robots(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get a list of all robots"""
    robots = db.query(Robot).offset(skip).limit(limit).all()
    return robots

@router.get("/{robot_id}", response_model=RobotResponse)
def get_robot(robot_id: str, db: Session = Depends(get_db)):
    """Get details of a specific robot"""
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Robot with ID '{robot_id}' not found"
        )
    return robot

@router.patch("/status/{robot_id}", response_model=RobotResponse)
def update_robot_status(robot_id: str, robot_update: RobotUpdate, db: Session = Depends(get_db)):
    """Update robot status (battery %, location, mode, error state)"""
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Robot with ID '{robot_id}' not found"
        )
    
    # Update only provided fields
    update_data = robot_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(robot, field, value)
    
    db.commit()
    db.refresh(robot)
    
    # Create log entry for status update
    changes = ", ".join([f"{k}: {v}" for k, v in update_data.items()])
    log = RobotLog(
        robot_id=robot_id,
        activity_type="status_change",
        message=f"Robot status updated: {changes}"
    )
    db.add(log)
    db.commit()
    
    return robot

@router.put("/{robot_id}", response_model=RobotResponse)
def update_robot(robot_id: str, robot_update: RobotUpdate, db: Session = Depends(get_db)):
    """Full update of robot (alternative to PATCH)"""
    return update_robot_status(robot_id, robot_update, db)

@router.delete("/{robot_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_robot(robot_id: str, db: Session = Depends(get_db)):
    """Delete a robot"""
    robot = db.query(Robot).filter(Robot.id == robot_id).first()
    if not robot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Robot with ID '{robot_id}' not found"
        )
    
    db.delete(robot)
    db.commit()
    return None

