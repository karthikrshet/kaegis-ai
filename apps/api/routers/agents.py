from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from apps.api.db.session import get_db
from apps.api.middleware.auth import get_current_user, require_permission
from apps.api.models.ai import Agent
from apps.api.models.user import User
from services.agents.base import AgentExecutionRequest, AgentExecutionResponse
from services.agents.orchestrator import (
    MultiAgentCollaborationRequest,
    MultiAgentCollaborationResponse,
    multi_agent_orchestrator,
)
from services.agents.specialized import create_specialized_agent

router = APIRouter(prefix="/agents", tags=["AI Agents Framework"])


@router.post("/execute", response_model=AgentExecutionResponse)
async def execute_single_agent(
    request: AgentExecutionRequest,
    current_user: User = Depends(require_permission("agent.run")),
):
    """Execute a single specialized AI Agent (Planner, Research, SQL, Vision, etc.)."""
    agent = create_specialized_agent(request.role_type)
    return await agent.run_task(request)


@router.post("/collaborate", response_model=MultiAgentCollaborationResponse)
async def execute_multi_agent_team(
    request: MultiAgentCollaborationRequest,
    current_user: User = Depends(require_permission("agent.run")),
):
    """Execute multi-agent team task with supervisor synthesis."""
    return await multi_agent_orchestrator.execute_team_task(request)


@router.get("/", response_model=list[dict[str, Any]])
async def list_agents(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List available AI agents in current workspace."""
    stmt = select(Agent)
    res = await db.execute(stmt)
    agents = res.scalars().all()
    if not agents:
        return [
            {"id": "agent_1", "name": "Atlas", "role_type": "planner", "model_name": "gpt-4o", "is_active": True},
            {"id": "agent_2", "name": "Athena", "role_type": "research", "model_name": "claude-3-5-sonnet-20240620", "is_active": True},
            {"id": "agent_3", "name": "DaVinci", "role_type": "coding", "model_name": "gpt-4o", "is_active": True},
            {"id": "agent_4", "name": "Oracle", "role_type": "sql", "model_name": "gpt-4o", "is_active": True},
            {"id": "agent_5", "name": "Argus", "role_type": "vision", "model_name": "gpt-4o", "is_active": True},
            {"id": "agent_6", "name": "Aegis", "role_type": "supervisor", "model_name": "gpt-4o", "is_active": True},
        ]
    return [
        {
            "id": a.id,
            "name": a.name,
            "role_type": a.role_type,
            "model_name": a.model_name,
            "is_active": a.is_active,
        }
        for a in agents
    ]
