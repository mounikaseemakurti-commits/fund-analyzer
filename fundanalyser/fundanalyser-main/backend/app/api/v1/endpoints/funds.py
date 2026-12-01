from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict
from app.services.pipeline_service import PipelineService
from app.schemas.fund import Fund

router = APIRouter()
pipeline = PipelineService()

@router.get("/funds/search", response_model=List[Dict[str, str]])
async def search_funds(q: str = Query(..., min_length=2)):
    return await pipeline.primary_provider.search_funds(q)

@router.get("/funds/{scheme_id}", response_model=Fund)
async def get_fund_details(scheme_id: str):
    fund_map, warnings = await pipeline.resolve_portfolio_funds(
        [type("HoldingMock", (), {"scheme_id": scheme_id, "scheme_name": scheme_id})()]
    )
    fund = list(fund_map.values())[0] if fund_map else None
    if not fund:
        raise HTTPException(status_code=404, detail=f"Scheme ID '{scheme_id}' not found.")
    return fund
