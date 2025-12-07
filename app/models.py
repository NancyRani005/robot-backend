from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
import enum

class RobotMode(str, enum.Enum):
    IDLE = "idle"
    CHARGING = "charging"
    ACTIVE = "active"

class Robot(Base):
    __tablename__ = "robots"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    type = Column(String, nullable=False)
    status = Column(String, default="active")
    battery_percentage = Column(Float, default=100.0)
    location = Column(String, nullable=True)
    mode = Column(SQLEnum(RobotMode), default=RobotMode.IDLE)
    error_state = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship with logs
    logs = relationship("RobotLog", back_populates="robot", cascade="all, delete-orphan")

class RobotLog(Base):
    __tablename__ = "robot_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    robot_id = Column(String, ForeignKey("robots.id"), nullable=False, index=True)
    activity_type = Column(String, nullable=False)  # e.g., "movement", "error", "status_change"
    message = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationship with robot
    robot = relationship("Robot", back_populates="logs")

