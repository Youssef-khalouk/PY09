
from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from enum import Enum
from typing import Optional


class ContactType(Enum):
    Radio = "radio"
    Visual = "visual"
    Physical = "physical"
    Telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: Enum
    signal_strength: float = Field(gt=.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def validate_id(self):
        if not self.contact_id.starts_with("AC"):
            raise ValueError("contact_id must start with 'AC'")
        return self

    @model_validator(mode="after")
    def validate_contact_type(self):
        if self.contact_type == ContactType.Physical:
            if not self.is_verified:
                raise ValueError("contact_type is not physical type.")
        return self

    @model_validator(mode="after")
    def validate_cntact_witness(self):
        if self.contact_type == ContactType.Telepathic:
            if self.witness_count < 3:
                raise ValueError(f"{self.witness_count} is not enugh witnesses!")
        return self

    @model_validator(mode="after")
    def validate_signals(self):
        if self.signal_strength > 7.0:
            if not self.message_received:
                raise ValueError(
                    "Strong signal, received message must present")
        return self


def main():
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")

    alien = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.now(),
        location="Area 51, Nevada",
        contact_type=ContactType.Radio,
        signal_strength=8.5,
        witness_count=5,
        message_received='Greetings from Zeta Reticuli'
    )


if __name__ == "__main__":
    main()
