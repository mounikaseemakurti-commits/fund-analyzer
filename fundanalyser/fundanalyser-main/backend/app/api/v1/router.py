from fastapi import APIRouter
from app.api.v1.endpoints import health, funds, portfolio, analytics

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(funds.router, tags=["Funds"])
api_router.include_router(portfolio.router, tags=["Portfolio Analysis"])
api_router.include_router(analytics.router, tags=["Raw Analytics"])
