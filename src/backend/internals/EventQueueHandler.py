from threading import Lock
from collections import deque 

MAX_QUEUE_SIZE = 10_000  # Maximum size for each queue

class EventQueueHandler:
    """A class to handle the event queues for the different components."""

    def __init__(self):
        self._lock = Lock()

        self.ai_queue = deque() # queue designated for the AI route/server
        self.fe_queue = deque() # queue designated for the FE route/server
        self.pt_queue = deque() # queue designated for the PT route/server
        self.mock_queue = deque() # queue to mock data for testing purposes

    def get_ai_queue(self):
        with self._lock:
            q = self.ai_queue.copy()
            self.ai_queue.clear()
            return q

    def get_fe_queue(self):
        with self._lock:
            q = self.fe_queue.copy()
            self.fe_queue.clear()
            return q

    def get_pt_queue(self):
        with self._lock:
            q = self.pt_queue.copy()
            self.pt_queue.clear()
            return q

    def add_entry(self, state):
        """Adds a state update to all queues."""
        with self._lock:
            self.ai_queue.append(state)
            self.fe_queue.append(state)

            # check size
            if len(self.ai_queue) > MAX_QUEUE_SIZE:
                self.ai_queue.popleft()

            if len(self.fe_queue) > MAX_QUEUE_SIZE:
                self.fe_queue.popleft()

    def add_action(self, action):
        """Adds an action to the physical twin queue"""
        with self._lock:
            self.pt_queue.append(action)

            if len(self.pt_queue) > MAX_QUEUE_SIZE:
                self.pt_queue.popleft()

    # Mock queue methods
    def add_mock_entry(self, state):
        """Adds a state update to the mock queue."""
        with self._lock:
            self.mock_queue.append(state)

            # check size
            if len(self.mock_queue) > MAX_QUEUE_SIZE:
                self.mock_queue.popleft()

    def get_mock_queue(self):
        with self._lock:
            q = self.mock_queue.copy()
            self.mock_queue.clear()
            return q
