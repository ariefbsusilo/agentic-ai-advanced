"""
Provides memory management for agent operations.
Stores, retrieves, and manages agent state.
"""
class AgentMemory:
    def __init__(self):
        self._memory = []

    def store(self, data: str):
        self._memory.append(data)

    def retrieve(self):
        return self._memory
