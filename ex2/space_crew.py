
from pydantic import BaseModel, Field, ValidationError
from enum import Enum


class Rank(Enum):
    Cadet = "cadet"
    Officer = "officer"
    Lieutenant = "lieutenant"
    Captain = "captain"
    Commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_lingth=10)
    name: str = Field(min_length=2, max_lingth=50)
    rank: Rank
    age: int = Field(lt=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(lt=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_data: datetime
    duration_days: int = Field(gt=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(defult="planned")
    budget_millions: float = Field(gt=1.0, lt=10000.0)
