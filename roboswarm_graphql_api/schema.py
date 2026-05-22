
import strawberry
from typing import List
from api.models import Robot
from roboswarm_graphql_api.roboswarm_graphql_api.types import RobotType
from .types import RobotType


@strawberry.type
class Query:
    @strawberry.field
    def robots(self) -> list[RobotType]:
       robots= RobotType.objects.all()
       return [
           RobotType(
               id=robot.id,
               name=robot.name,
               model_number=robot.model_number,
               manufacturer=robot.manufacturer,
               battery_level=robot.battery_level,
               create_at=robot.create_at
           )
           for robot in robots
       ]

@strawberry.field
def robot_by_id(self, id: strawberry.ID) -> optionnal[RobotType]:
    try:
        robot = Robot.objects.get(id=id)
        return RobotType(
            id=robot.id,
            name=robot.name,
            model_number=robot.model_number,
            manufacturer=robot.manufacturer,
            battery_level=robot.battery_level,
            create_at=robot.create_at
        )
    
    
    except Robot.DoesNotExist:
        raise strawberry.ObjectDoesNotExist()
    
@strawberry.type
class RobotInput:
    name: str
    model_number: str
    manufacturer: str
    battery_level: float
    
@strawberry.mutation
def create_robot(self, robot: RobotInput) -> RobotType:
    robot = Robot.objects.create(
        name=robot.name,
        model_number=robot.model_number,
        manufacturer=robot.manufacturer,
        battery_level=robot.battery_level
    )
    return RobotType(
        id=robot.id,
        name=robot.name,
        model_number=robot.model_number,
        manufacturer=robot.manufacturer,
        battery_level=robot.battery_level,
        create_at=robot.create_at
    )
    


schema = strawberry.Schema(query=Query, mutation=Mutation)