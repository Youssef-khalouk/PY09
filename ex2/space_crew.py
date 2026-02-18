
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class Rank(Enum):
    Cadet = "cadet"
    Officer = "officer"
    Lieutenant = "lieutenant"
    Captain = "captain"
    Commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_data: datetime
    duration_days: int = Field(gt=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(gt=1.0, lt=10000.0)

    @model_validator(mode="after")
    def validate_massion_id(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("mission ID must start with 'M'")
        return self

    @model_validator(mode="after")
    def validate_captain_or_commander(self):
        for crewmember in self.crew:
            if (crewmember.rank == Rank.Captain or
                    crewmember.rank == Rank.Commander):
                return self
        raise ValueError(
            "Mission must have at least one Commander or Captain")

    @model_validator(mode="after")
    def validate_long_mission(self):
        if self.duration_days > 365:
            count = 0
            for crowmember in self.crew:
                if crowmember.years_experience >= 5:
                    count += 1
            if count < len(self.crew):
                raise ValueError(
                    "long mission need 50% experienced crew(5+years)")
        return self

    @model_validator(mode="after")
    def validate_members_active(self):
        for crowmember in self.crew:
            if not crowmember.is_active:
                raise ValueError("all crew members must be active")
        return self


def main():
    print("Space Mission Crew Validation")

    try:
        print("\n========================================")
        print("Valid mission created:")

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_data=datetime.now(),
            duration_days=900,
            crew=[
                    CrewMember(
                        member_id="CM001",
                        name="Sarah Connor",
                        rank=Rank.Commander,
                        age=40,
                        specialization="Mission Command",
                        years_experience=10,
                        is_active=True),
                    CrewMember(
                        member_id="CM002",
                        name="John Smith",
                        rank=Rank.Lieutenant,
                        age=30,
                        specialization="Navigation",
                        years_experience=5,
                        is_active=True),
                    CrewMember(
                        member_id="CM003",
                        name="Alice Johnson",
                        rank=Rank.Officer,
                        age=42,
                        specialization="Engineering",
                        years_experience=20,
                        is_active=True,)
            ],
            budget_millions=2500.0,

        )
        print("Mission:", mission.mission_name)
        print("ID:", mission.mission_id)
        print("Destination:", mission.destination)
        print("Duration:", mission.duration_days, "Days")
        print(f"Budget: ${mission.budget_millions}M")
        print("Crew size:", len(mission.crew))
        print("Crew members:")
        for crew_member in mission.crew:
            print("    - ", crew_member.name, end="")
            print(f" ({crew_member.rank.value}) ", end="")
            print("-", crew_member.specialization)

    except ValidationError as e:
        print("\n".join(error["msg"] for error in e.errors()))

    try:
        print("\n========================================")
        print("Expected validation error:")

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_data=datetime.now(),
            duration_days=900,
            crew=[
                    CrewMember(
                        member_id="CM001",
                        name="Alix sheen",
                        rank=Rank.Cadet,
                        age=40,
                        specialization="Mission Cadet",
                        years_experience=12,
                        is_active=True),
                    CrewMember(
                        member_id="CM002",
                        name="John Smith",
                        rank=Rank.Lieutenant,
                        age=30,
                        specialization="Navigation",
                        years_experience=5,
                        is_active=True),
                    CrewMember(
                        member_id="CM003",
                        name="Alice Johnson",
                        rank=Rank.Officer,
                        age=42,
                        specialization="Engineering",
                        years_experience=20,
                        is_active=True,)
            ],
            budget_millions=2500.0,

        )
        print("Mission:", mission.mission_name)
        print("ID:", mission.mission_id)
        print("Destination:", mission.destination)
        print("Duration:", mission.duration_days, "Days")
        print(f"Budget: ${mission.budget_millions}M")
        print("Crew size:", len(mission.crew))
        print("Crew members:")
        for crew_member in mission.crew:
            print("    - ", crew_member.name, end="")
            print(f" ({crew_member.rank.value}) ", end="")
            print("-", crew_member.specialization)

    except ValidationError as e:
        print("\n".join(error["msg"] for error in e.errors()))

    try:
        print("\n========================================")
        print("Valid mission created:")

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_data=datetime.now(),
            duration_days=900,
            crew=[
                    CrewMember(
                        member_id="CM001",
                        name="Rayen Zoldic",
                        rank=Rank.Commander,
                        age=40,
                        specialization="Mission Command",
                        years_experience=4,
                        is_active=True),
                    CrewMember(
                        member_id="CM002",
                        name="Jorje Jinor",
                        rank=Rank.Lieutenant,
                        age=30,
                        specialization="Navigation",
                        years_experience=2,
                        is_active=True),
                    CrewMember(
                        member_id="CM003",
                        name="John Sina",
                        rank=Rank.Officer,
                        age=70,
                        specialization="Engineering",
                        years_experience=20,
                        is_active=True),
                    CrewMember(
                        member_id="CM004",
                        name="Alix Haron",
                        rank=Rank.Lieutenant,
                        age=20,
                        specialization="Navigation",
                        years_experience=5,
                        is_active=True)
            ],
            budget_millions=2500.0,

        )
        print("Mission:", mission.mission_name)
        print("ID:", mission.mission_id)
        print("Destination:", mission.destination)
        print("Duration:", mission.duration_days, "Days")
        print(f"Budget: ${mission.budget_millions}M")
        print("Crew size:", len(mission.crew))
        print("Crew members:")
        for crew_member in mission.crew:
            print("    - ", crew_member.name, end="")
            print(f" ({crew_member.rank.value}) ", end="")
            print("-", crew_member.specialization)

    except ValidationError as e:
        print("\n".join(error["msg"] for error in e.errors()))


if __name__ == "__main__":
    main()
