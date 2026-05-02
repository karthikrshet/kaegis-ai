from typing import Any

from pydantic import BaseModel, Field


class AgentMemoryRecord(BaseModel):
    memory_id: str
    memory_type: str = Field(description="short_term | long_term | episodic | semantic | organization")
    agent_id: str
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class AgentMemoryManager:
    def __init__(self):
        self.memories: list[AgentMemoryRecord] = []

    async def store_memory(self, memory: AgentMemoryRecord) -> AgentMemoryRecord:
        """Store short-term, long-term, episodic, or semantic memory for specialized agents."""
        self.memories.append(memory)
        return memory

    async def recall_memories(self, agent_id: str, query: str, top_k: int = 5) -> list[AgentMemoryRecord]:
        """Recall relevant episodic and semantic memories for reasoning grounding."""
        return [m for m in self.memories if m.agent_id == agent_id][:top_k]


agent_memory_manager = AgentMemoryManager()
