from threading import Lock


class EventQueueHandler:
    """A class to handle the event queues for the different components."""

    def __init__(self):
        self.ai_queue = [] # queue designated for the AI route/server
        self.fe_queue = [] # queue designated for the FE route/server
        self.mock_queue = [] # queue to mock data for testing purposes
        self._lock = Lock()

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

    def add_state(self, state):
        """Adds a state update to all queues."""
        with self._lock:
            self.ai_queue.append(state)
            self.fe_queue.append(state)

    # Mock queue methods
    def add_mock_state(self, state):
        """Adds a state update to the mock queue."""
        with self._lock:
            self.mock_queue.append(state)

    def get_mock_queue(self):
        with self._lock:
            q = self.mock_queue.copy()
            self.mock_queue.clear()
            return q
