

from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=1, le=20)
    power_level: float = Field(gt=0.0, le=100.0)
    oxygen_level: float = Field(gt=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    print("Space Station Data Validation")

    try:
        print("\n========================================")
        print("Valid station created:")
        station1 = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now()
        )
        print("ID:", station1.station_id)
        print("Name:", station1.name)
        print("Crew:", station1.crew_size, "people")
        print(f"Power: {station1.power_level}%")
        print(f"Oxygen: {station1.oxygen_level}%")
        print("Status:",
              "Operational" if station1.is_operational else "Non Operational")

    except ValidationError as e:
        print("\n".join(error["msg"] for error in e.errors()))

    try:
        print("\n========================================")
        print("Expected validation error:")
        station2 = SpaceStation(
            station_id="ISS002",
            name="International Space Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now()
        )
        print("ID:", station2.station_id)
        print("Name:", station2.name)
        print("Crew:", station2.crew_size, "people")
        print(f"Power: {station2.power_level}%")
        print(f"Oxygen: {station2.oxygen_level}%")
        print("Status:",
              "Operational" if station2.is_operational else "Non Operational")

    except ValidationError as e:
        print("\n".join(error["msg"] for error in e.errors()))


if __name__ == "__main__":
    main()
