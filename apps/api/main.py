import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from apps.api.core.config import settings
from apps.api.middleware.tenant import TenantMiddleware
from apps.api.routers import (
    agents,
    analytics,
    billing,
    compliance,
    data_governance,
    eval_lab,
    events,
    feature_flags,
    filesystem,
    gateway,
    governance,
    identity,
    infrastructure_ops,
    jobs,
    llm_gateway,
    llmops,
    marketplace,
    notifications,
    prompt_studio,
    rag,
    realtime,
    search,
    secrets,
    security_center,
    workflows,
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.TAGLINE,
    version=settings.VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Tenant Context Middleware
app.add_middleware(TenantMiddleware)


@app.on_event("startup")
async def on_startup():
    from apps.api.db.init_db import init_db

    try:
        await init_db()
    except Exception as e:
        print(f"[Aegis Startup Warning]: DB init skipped: {e!s}")


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    response.headers["X-Process-Time-MS"] = f"{round(process_time, 2)}"
    return response


# Include Core & Enterprise Routers
app.include_router(llm_gateway.router, prefix=settings.API_V1_STR)
app.include_router(rag.router, prefix=settings.API_V1_STR)
app.include_router(agents.router, prefix=settings.API_V1_STR)
app.include_router(workflows.router, prefix=settings.API_V1_STR)
app.include_router(governance.router, prefix=settings.API_V1_STR)
app.include_router(llmops.router, prefix=settings.API_V1_STR)
app.include_router(identity.router, prefix=settings.API_V1_STR)
app.include_router(billing.router, prefix=settings.API_V1_STR)
app.include_router(gateway.router, prefix=settings.API_V1_STR)
app.include_router(search.router, prefix=settings.API_V1_STR)
app.include_router(notifications.router, prefix=settings.API_V1_STR)
app.include_router(feature_flags.router, prefix=settings.API_V1_STR)
app.include_router(data_governance.router, prefix=settings.API_V1_STR)
app.include_router(compliance.router, prefix=settings.API_V1_STR)
app.include_router(eval_lab.router, prefix=settings.API_V1_STR)
app.include_router(prompt_studio.router, prefix=settings.API_V1_STR)
app.include_router(filesystem.router, prefix=settings.API_V1_STR)
app.include_router(marketplace.router, prefix=settings.API_V1_STR)
app.include_router(security_center.router, prefix=settings.API_V1_STR)
app.include_router(analytics.router, prefix=settings.API_V1_STR)
app.include_router(realtime.router, prefix=settings.API_V1_STR)
app.include_router(jobs.router, prefix=settings.API_V1_STR)
app.include_router(secrets.router, prefix=settings.API_V1_STR)
app.include_router(events.router, prefix=settings.API_V1_STR)
app.include_router(infrastructure_ops.router, prefix=settings.API_V1_STR)


@app.get("/")
async def root():
    return {
        "platform": settings.PROJECT_NAME,
        "tagline": settings.TAGLINE,
        "version": settings.VERSION,
        "status": "OPERATIONAL",
        "documentation": "/docs",
    }


@app.get("/healthz")
async def health_check():
    return {"status": "HEALTHY", "environment": settings.ENVIRONMENT, "timestamp": time.time()}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
