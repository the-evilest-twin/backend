import asyncio
import datetime
import random
import time
import datetime


from backend.contracts.state import State
from backend.contracts.action import Action, Command

_sequence_id = 0
_start_time = time.monotonic()

async def generate_mock_data(state):
    """Generates mock data and adds it to the event queue."""
    while True:
        mock_state = _generate_mock_state()

        state.state_queue.add_mock_entry(mock_state)

        # mock_action = _generate_mock_action()
        mock_action = _generate_mock_action()

        state.action_queue.add_mock_entry(mock_action)

        await asyncio.sleep(0.01)


def _generate_mock_state() -> State:
    """Generates a mock state update."""
    global _sequence_id
    _sequence_id += 1

    return State(
        timestamp_ms=int((time.monotonic() - _start_time) * 1000),
        sequence_id=_sequence_id,
        us_front_distance_mm=random.randint(30, 2500),
        motor_rl_speed_deg_s=random.randint(-720, 720),
        motor_rl_angle_deg=random.randint(0, 360),
        motor_rr_speed_deg_s=random.randint(-720, 720),
        motor_rr_angle_deg=random.randint(0, 360),
        motor_steer_speed_deg_s=random.randint(-180, 180),
        motor_steer_angle_deg=random.randint(-45, 45),
        ir_proximity_pct=random.randint(0, 100),
        gyro_yaw_rate_deg_s=random.randint(-250, 250),
        gyro_yaw_angle_deg=random.randint(-180, 180),
    )

def _generate_mock_action() -> Action:
    """Generates a mock action."""
    return Action(
        timestamp=datetime.datetime.now(datetime.timezone.utc),
        command=random.choice(list(Command)),
    )