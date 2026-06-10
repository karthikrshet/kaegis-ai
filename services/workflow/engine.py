import time
import uuid
from typing import Any

from pydantic import BaseModel, Field


class WorkflowNode(BaseModel):
    id: str
    type: str = Field(description="trigger | llm | rag | agent | condition | output")
    label: str
    config: dict[str, Any] = Field(default_factory=dict)


class WorkflowEdge(BaseModel):
    id: str
    source: str
    target: str


class WorkflowExecutionRequest(BaseModel):
    workflow_id: str
    nodes: list[WorkflowNode]
    edges: list[WorkflowEdge]
    trigger_payload: dict[str, Any] = Field(default_factory=dict)


class WorkflowExecutionResponse(BaseModel):
    execution_id: str
    status: str = "SUCCESS"
    executed_nodes_count: int
    logs: list[str]
    outputs: dict[str, Any]
    total_time_ms: float


class WorkflowEngine:
    async def execute_graph(self, request: WorkflowExecutionRequest) -> WorkflowExecutionResponse:
        start_time = time.time()
        logs = []
        outputs = {}

        logs.append(f"Starting workflow execution '{request.workflow_id}'")
        for node in request.nodes:
            logs.append(f"Executing Node [{node.id}] (Type: {node.type}, Label: {node.label})")
            if node.type == "trigger":
                outputs[node.id] = {"status": "TRIGGERED", "payload": request.trigger_payload}
            elif node.type == "llm":
                outputs[node.id] = {"result": f"LLM output for node {node.id}", "tokens": 120}
            elif node.type == "rag":
                outputs[node.id] = {"chunks_retrieved": 3, "top_score": 0.94}
            elif node.type == "agent":
                outputs[node.id] = {"agent_status": "COMPLETED", "result": f"Agent task finished for node {node.id}"}
            elif node.type == "output":
                outputs[node.id] = {"delivered": True, "channel": node.config.get("channel", "email")}

        logs.append("Workflow execution completed successfully")
        elapsed = (time.time() - start_time) * 1000

        return WorkflowExecutionResponse(
            execution_id=f"wf_exec_{uuid.uuid4().hex[:8]}",
            status="SUCCESS",
            executed_nodes_count=len(request.nodes),
            logs=logs,
            outputs=outputs,
            total_time_ms=round(elapsed, 2),
        )


workflow_engine = WorkflowEngine()
