from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class State(BaseModel):
    """State (σ) as reported by the robot."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    timestamp: AwareDatetime = Field(description="Measurement time")
    rotation_1: float = Field(description="Radians")
    rotation_2: float = Field(description="Radians")
    steer_rotation: float = Field(description="Radians")
    distance: float = Field(description="Metres")
    