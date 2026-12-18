from enum import Enum

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

class Command(Enum):
    """Action types (a_t)."""

    CMD_GO_STRAIGHT = "0"
    CMD_TURN_LEFT = "1"
    CMD_TURN_RIGHT = "2"
    CMD_STOP = "3"


class Action(BaseModel):
    """Action (a). Fields are TBD."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    timestamp: AwareDatetime = Field(description="Timesamp the action should be executed")
    command: Command = Field(description="Command to be executed")
