class EventQueueHandler:
    """A class to handle the event queues for the different components."""

    def __init__(self):
        self.ai_queue = [] # queue designated for the AI route/server
        self.fe_queue = [] # queue designated for the FE route/server
        self.mock_queue = [] # queue to mock data for testing purposes

    def get_ai_queue(self):
        q = self.ai_queue.copy()
        self.ai_queue.clear()
        return q

    def get_fe_queue(self):
        q = self.fe_queue.copy()
        self.fe_queue.clear()
        return q

    def add_state(self, state):
        """Adds a state update to all queues."""
        self.ai_queue.append(state)
        self.fe_queue.append(state)

    def get_mock_queue(self):
        q = self.mock_queue.copy()
        self.mock_queue.clear()
        return q
