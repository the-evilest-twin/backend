from fastapi import FastAPI
from .contracts import State, Action

app = FastAPI()

@app.get("/state")
def get_state(n: int) -> list[State]:
    """ Returns a list of the last n State updates. """
    return [ State(
        timestamp="2026-12-16T14:06:07.735Z",
        rotation_1=0,
        rotation_2=0,
        steer_rotation=0,
        distance=0
    ) ]

@app.post("/state")
def post_state(state: State):
    """ Post a state update from the physical robot. """
    return {"state": state}

@app.post("/action")
def post_action(action: Action):
    """ Propose an action to be executed by the physical robot. """
    return {"action": action}

