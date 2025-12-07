from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from models import RobotMode

# Robot Schemas
class RobotCreate(BaseModel):
    id: str = Field(..., description="Unique robot identifier")
    name: str = Field(..., min_length=1, description="Robot name")
    type: str = Field(..., min_length=1, description="Robot type")
    status: Optional[str] = Field(default="active", description="Robot status")
    battery_percentage: Optional[float] = Field(default=100.0, ge=0, le=100, description="Battery percentage")
    location: Optional[str] = Field(default=None, description="Robot location")
    mode: Optional[RobotMode] = Field(default=RobotMode.IDLE, description="Robot mode")
    error_state: Optional[str] = Field(default=None, description="Error state if any")

class RobotUpdate(BaseModel):
    status: Optional[str] = None
    battery_percentage: Optional[float] = Field(None, ge=0, le=100)
    location: Optional[str] = None
    mode: Optional[RobotMode] = None
    error_state: Optional[str] = None

class RobotResponse(BaseModel):
    id: str
    name: str
    type: str
    status: str
    battery_percentage: float
    location: Optional[str]
    mode: RobotMode
    error_state: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Log Schemas
class LogCreate(BaseModel):
    robot_id: str = Field(..., description="Robot ID")
    activity_type: str = Field(..., min_length=1, description="Type of activity (e.g., movement, error, status_change)")
    message: str = Field(..., min_length=1, description="Log message")

class LogResponse(BaseModel):
    id: int
    robot_id: str
    activity_type: str
    message: str
    timestamp: datetime
    
    class Config:
        from_attributes = True

# Vision Results Schema (Bonus)
class VisionResult(BaseModel):
    robot_id: str = Field(..., description="Robot ID")
    result_data: dict = Field(..., description="Vision processing results")
    timestamp: Optional[datetime] = None

# Error Response Schema
class ErrorResponse(BaseModel):
    detail: str
    status_code: int

