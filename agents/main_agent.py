"""
Defines the main agent class, orchestrating actions and managing sub-agents.
"""
from agents.sub_agent import SubAgent
from agents.memory import AgentMemory

class MainAgent:
    def __init__(self, memory: AgentMemory):
        self.memory = memory
        self.sub_agent = SubAgent(memory)

    def run(self, instruction: str):
        self.memory.store(f"Instruction received: {instruction}")
        result = self.sub_agent.execute_task(instruction)
        self.memory.store(f"Sub-agent result: {result}")
        return result
