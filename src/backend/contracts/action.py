from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class Action(BaseModel):
    """Action (a). Fields are TBD."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    timestamp: AwareDatetime = Field(description="Timesamp the action should be executed")
