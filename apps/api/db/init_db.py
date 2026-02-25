import asyncio
import logging

from sqlalchemy import select

from apps.api.core.security import hash_api_key, hash_password
from apps.api.db.session import AsyncSessionLocal, Base, async_engine
from apps.api.models.ai import Agent, AuditLog, RAGCollection, Workflow
from apps.api.models.rbac import Permission, Role, RolePermission, UserRole
from apps.api.models.tenant import Organization, Project, Workspace
from apps.api.models.user import APIKey, User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("aegis.init_db")


async def init_db():
    """Create all database tables and seed production enterprise default data."""
    logger.info("Initializing Aegis AI Platform Database Schemas...")

    # Import all models to ensure metadata registration
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # Check if already seeded
        stmt = select(Organization).where(Organization.slug == "mastercard-enterprise")
        res = await db.execute(stmt)
        existing_org = res.scalar_one_or_none()

        if existing_org:
            logger.info("Database already seeded with enterprise organization.")
            return

        logger.info("Seeding Enterprise Default Data...")

        # 1. Organization & Workspace
        org = Organization(
            name="Mastercard Enterprise AI Division",
            slug="mastercard-enterprise",
            billing_email="billing@mastercard.com",
            plan_tier="enterprise",
            is_active=True,
        )
        db.add(org)
        await db.flush()

        ws = Workspace(
            organization_id=org.id,
            name="Financial AI & Risk Operations",
            slug="fin-risk-ops",
            description="Enterprise AI Workspace for RAG, Multi-Agent Collaboration, and SOC Monitoring",
        )
        db.add(ws)
        await db.flush()

        proj = Project(
            organization_id=org.id,
            workspace_id=ws.id,
            name="Core Banking AI Copilot",
            description="Copilot application for fraud analysis and automated compliance auditing",
        )
        db.add(proj)

        # 2. Permissions & System Roles
        perm_codes = [
            ("agent.run", "Execute AI Agents", "agents"),
            ("agent.create", "Create AI Agents", "agents"),
            ("rag.build", "Build RAG Knowledge Base", "rag"),
            ("dataset.upload", "Upload RAG Documents", "rag"),
            ("workflow.execute", "Execute Visual Workflows", "workflows"),
            ("prompt.create", "Manage Prompt Registry", "llmops"),
            ("audit.read", "View Audit Logs & Compliance", "governance"),
            ("security.manage", "Manage AI Threat Firewall", "security"),
            ("billing.read", "View Billing & Invoices", "billing"),
            ("model.deploy", "Deploy Models & Fine-Tuning", "mlops"),
        ]

        permissions_map = {}
        for code, name, cat in perm_codes:
            p = Permission(code=code, name=name, category=cat)
            db.add(p)
            permissions_map[code] = p
        await db.flush()

        role_owner = Role(
            organization_id=org.id,
            name="Organization Owner",
            code="org_owner",
            description="Full administrative access across all workspace resources",
            is_system_role=True,
        )
        db.add(role_owner)
        await db.flush()

        for p in permissions_map.values():
            rp = RolePermission(role_id=role_owner.id, permission_id=p.id)
            db.add(rp)

        # 3. Superuser / Demo User
        user = User(
            email="demo@aegis.ai",
            hashed_password=hash_password("AegisEnterprise2026!"),
            full_name="Aegis Principal AI Engineer",
            is_active=True,
            is_superuser=True,
        )
        db.add(user)
        await db.flush()

        user_role = UserRole(
            user_id=user.id,
            organization_id=org.id,
            workspace_id=ws.id,
            role_id=role_owner.id,
        )
        db.add(user_role)

        # Demo API Key
        raw_key = "aegis_live_enterprise_demo_key_998877"
        api_key_obj = APIKey(
            user_id=user.id,
            organization_id=org.id,
            workspace_id=ws.id,
            name="Production CI/CD Service Key",
            key_prefix="aegis_live_",
            hashed_key=hash_api_key(raw_key),
            scopes="*",
        )
        db.add(api_key_obj)

        # 4. Default Specialized Agents
        agents = [
            Agent(
                organization_id=org.id,
                workspace_id=ws.id,
                name="Atlas",
                role_type="planner",
                description="Planner Agent for enterprise task decomposition",
                system_prompt="You are Atlas, the Master Task Planner for Aegis AI Platform.",
                model_provider="openai",
                model_name="gpt-4o",
            ),
            Agent(
                organization_id=org.id,
                workspace_id=ws.id,
                name="Athena",
                role_type="research",
                description="Research Agent for technical whitepaper synthesis and RAG retrieval",
                system_prompt="You are Athena, the Senior AI Researcher.",
                model_provider="anthropic",
                model_name="claude-3-5-sonnet-20240620",
            ),
            Agent(
                organization_id=org.id,
                workspace_id=ws.id,
                name="DaVinci",
                role_type="coding",
                description="Coding Agent for TypeScript, Python, and SQL synthesis",
                system_prompt="You are DaVinci, Staff Software Engineer.",
                model_provider="openai",
                model_name="gpt-4o",
            ),
            Agent(
                organization_id=org.id,
                workspace_id=ws.id,
                name="Aegis Supervisor",
                role_type="supervisor",
                description="Supervisor Agent for output validation and guardrail compliance",
                system_prompt="You are Aegis, Supervisor Agent for AI Governance.",
                model_provider="openai",
                model_name="gpt-4o",
            ),
        ]

        for a in agents:
            db.add(a)

        # 5. Default RAG Collection
        rag_col = RAGCollection(
            organization_id=org.id,
            workspace_id=ws.id,
            name="Enterprise Knowledge Base",
            vector_db_type="pgvector",
            embedding_model="text-embedding-3-small",
            total_documents=14,
            total_vectors=450,
        )
        db.add(rag_col)

        # 6. Default Visual Workflow
        wf = Workflow(
            organization_id=org.id,
            workspace_id=ws.id,
            name="Enterprise Document Analysis & Summary Pipeline",
            description="Trigger on Doc Upload -> RAG Chunking -> LLM Summarization -> Email Dispatch",
            nodes_graph={"nodes": [{"id": "n1", "type": "trigger"}, {"id": "n2", "type": "rag"}, {"id": "n3", "type": "llm"}]},
            edges_graph={"edges": [{"source": "n1", "target": "n2"}, {"source": "n2", "target": "n3"}]},
            is_published=True,
        )
        db.add(wf)

        # 7. Initial Audit Log
        audit = AuditLog(
            organization_id=org.id,
            workspace_id=ws.id,
            user_id=user.id,
            action="platform.initialize",
            resource_type="system",
            ip_address="127.0.0.1",
            status="SUCCESS",
            payload_redacted={"init": "Aegis AI Platform initial seed completed"},
        )
        db.add(audit)

        await db.commit()
        logger.info("Database initialization and enterprise seed completed successfully!")


if __name__ == "__main__":
    asyncio.run(init_db())
