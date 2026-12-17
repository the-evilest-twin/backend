import asyncio
import random
from datetime import datetime, timezone

from backend.contracts.state import State


async def generate_mock_data(event_queue_handler):
    """Generates mock data and adds it to the event queue."""
    while True:
        mock_state = _generate_mock_state()
        event_queue_handler.mock_queue.append(mock_state)
        await asyncio.sleep(0.5)


def _generate_mock_state() -> State:
    """Generates a mock state update."""
    return State(
        timestamp=datetime.now(timezone.utc),
        rotation_1=random.randint(0, 360),
        rotation_2=random.randint(0, 360),
        steer_rotation=random.randint(-45, 45),
        distance=random.uniform(0.0, 100.0),
    )