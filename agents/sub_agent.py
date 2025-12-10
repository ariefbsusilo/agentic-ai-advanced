"""
Defines a sub-agent for specific subtasks within the main agent workflow.
"""
from agents.memory import AgentMemory

class SubAgent:
    def __init__(self, memory: AgentMemory):
        self.memory = memory

    def execute_task(self, task: str):
        self.memory.store(f"Executing sub-task: {task}")
        return f"Completed sub-task: '{task}'"
