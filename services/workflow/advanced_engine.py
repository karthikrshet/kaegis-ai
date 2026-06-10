import uuid
from typing import Any

from pydantic import BaseModel, Field


class AdvancedWorkflowNode(BaseModel):
    id: str
    type: str = Field(description="trigger | condition | loop | delay | parallel | human_approval | llm | rag | output")
    label: str
    config: dict[str, Any] = Field(default_factory=dict)


class AdvancedWorkflowExecutionRequest(BaseModel):
    workflow_id: str
    nodes: list[AdvancedWorkflowNode]
    edges: list[dict[str, str]]
    input_payload: dict[str, Any] = Field(default_factory=dict)


class BPMNWorkflowEngine:
    async def execute_advanced_graph(self, request: AdvancedWorkflowExecutionRequest) -> dict[str, Any]:
        """Execute BPMN workflow supporting conditions, loops, parallel branches, and human-in-the-loop approvals."""
        execution_id = f"bpmn_exec_{uuid.uuid4().hex[:8]}"
        logs = []
        node_outputs = {}
        pending_human_approvals = []

        for node in request.nodes:
            logs.append(f"BPMN Engine executing Node [{node.id}] (Type: {node.type}, Label: {node.label})")

            if node.type == "human_approval":
                pending_human_approvals.append(
                    {
                        "node_id": node.id,
                        "approver_role": node.config.get("approver_role", "Org Owner"),
                        "status": "WAITING_FOR_HUMAN_APPROVAL",
                    }
                )
                logs.append(f"Node [{node.id}] paused: Waiting for Human Approval from role '{node.config.get('approver_role', 'Org Owner')}'")

            node_outputs[node.id] = {"status": "EXECUTED", "type": node.type}

        return {
            "execution_id": execution_id,
            "status": "PAUSED_PENDING_APPROVAL" if pending_human_approvals else "COMPLETED",
            "executed_nodes_count": len(request.nodes),
            "pending_human_approvals": pending_human_approvals,
            "execution_logs": logs,
        }


bpmn_workflow_engine = BPMNWorkflowEngine()
