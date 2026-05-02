from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class ToolDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, Any]


class AgentMessage(BaseModel):
    sender: str
    recipient: str
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class AgentExecutionRequest(BaseModel):
    agent_id: str
    role_type: str = Field(description="planner | research | coding | sql | vision | finance | legal | hr | support | supervisor")
    task: str
    context: dict[str, Any] = Field(default_factory=dict)


class AgentExecutionResponse(BaseModel):
    execution_id: str
    agent_name: str
    role_type: str
    result: str
    thought_process: list[str]
    tools_called: list[dict[str, Any]]
    execution_time_ms: float


class BaseAgent(ABC):
    def __init__(self, name: str, role_type: str, system_prompt: str):
        self.name = name
        self.role_type = role_type
        self.system_prompt = system_prompt
        self.memory: list[AgentMessage] = []

    @abstractmethod
    async def run_task(self, request: AgentExecutionRequest) -> AgentExecutionResponse:
        pass
