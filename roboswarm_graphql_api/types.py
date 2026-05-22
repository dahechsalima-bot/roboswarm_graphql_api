import strawberry
from typing import Optional
from api.models import Mission

@strawberry.django.type
class RobotType:
    id: strawberry.ID
    name: str
    model_number: str
    manufacturer: str
    battery_level: float
    create_at: strawberry.Datetime
    TechnicalSpecificationType: "TechnicalSpecificationType"
    
@strawberry.django.type
class DroneType:
    id: strawberry.ID
    name: str
    serial_number: str
    is_autonomous: bool
    battery_level: float
@strawberry.django.type
class TechnicalSpecificationType:
    id: strawberry.ID
    cpu: str
    memory_gb: int
    firmware_version: str
    RobotType: RobotType
@strawberry.django.type
class TelemetryType:
    id: strawberry.ID
    agent_id: strawberry.ID
    timestamp: str
    location: str
    velocity: str
    orientation: str
    sensors: str
@strawberry.type
class TaskType:
    id: strawberry.ID
    name: str
    description: str
    assigned_agent_id: strawberry.ID
    status: str
@strawberry.type
class MissionParticipationType:
    id: strawberry.ID
    name:str
    description:str
    start_time: strawberry.Datetime
    end_time: strawberry.Datetime
    status:MissionParticipationType.Status
    task:list[TaskType]
    