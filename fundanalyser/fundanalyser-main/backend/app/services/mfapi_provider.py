import httpx
from datetime import datetime, date
from typing import Dict, List, Optional
from app.core.config import settings
from app.core.logging import logger
from app.schemas.fund import Fund, FundHolding, AssetCategoryEnum
from app.services.data_provider import DataProviderInterface
from app.services.enriched_provider import EnrichedHoldingProvider

class MFAPIProvider(DataProviderInterface):
    def __init__(self, timeout: float = settings.EXTERNAL_API_TIMEOUT_SECONDS):
        self.timeout = timeout
        self.base_url = settings.MFAPI_BASE_URL
        self._cache: Dict[str, Dict] = {}

    async def get_fund(self, scheme_id_or_name: str) -> Optional[Fund]:
        # First check enriched holding DB
        enriched = EnrichedHoldingProvider.get_fund_by_id(scheme_id_or_name) or EnrichedHoldingProvider.find_by_name(scheme_id_or_name)
        
        # If scheme_id is numeric, attempt MFAPI lookup
        scheme_id = str(scheme_id_or_name).strip()
        if scheme_id.isdigit():
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    resp = await client.get(f"{self.base_url}/{scheme_id}")
                    if resp.status_code == 200:
                        data = resp.json()
                        if data.get("status") == "SUCCESS" and "meta" in data:
                            meta = data["meta"]
                            nav_history = data.get("data", [])
                            latest_nav = float(nav_history[0]["nav"]) if nav_history else 10.0
                            latest_date_str = nav_history[0]["date"] if nav_history else None
                            
                            nav_d = None
                            if latest_date_str:
                                try:
                                    nav_d = datetime.strptime(latest_date_str, "%d-%m-%Y").date()
                                except Exception:
                                    pass

                            # Infer category
                            cat_str = meta.get("scheme_category", "").upper()
                            category = AssetCategoryEnum.EQUITY
                            if "DEBT" in cat_str or "LIQUID" in cat_str or "BOND" in cat_str:
                                category = AssetCategoryEnum.DEBT
                            elif "HYBRID" in cat_str or "BALANCED" in cat_str:
                                category = AssetCategoryEnum.HYBRID
                            elif "COMMODITY" in cat_str or "GOLD" in cat_str:
                                category = AssetCategoryEnum.COMMODITY

                            holdings = enriched.holdings if enriched else []
                            benchmark = enriched.benchmark if enriched else None
                            expense_ratio = enriched.expense_ratio if enriched else None
                            aum_crores = enriched.aum_crores if enriched else None

                            return Fund(
                                scheme_id=scheme_id,
                                scheme_name=meta.get("scheme_name", scheme_id_or_name),
                                amc_name=meta.get("fund_house", "Mutual Fund AMC"),
                                category=category,
                                subcategory=meta.get("scheme_category", "Equity Scheme"),
                                nav=latest_nav,
                                nav_date=nav_d,
                                benchmark=benchmark,
                                expense_ratio=expense_ratio,
                                aum_crores=aum_crores,
                                risk_rating="High" if category == AssetCategoryEnum.EQUITY else "Moderate",
                                holdings=holdings
                            )
            except Exception as e:
                logger.warning(f"MFAPI lookup failed for scheme_id {scheme_id}: {str(e)}")

        # Fallback to enriched provider if present
        if enriched:
            return enriched

        return None

    async def search_funds(self, query: str) -> List[Dict[str, str]]:
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.get(f"{self.base_url}/search?q={query}")
                if resp.status_code == 200:
                    data = resp.json()
                    return [{"scheme_id": str(item["schemeCode"]), "scheme_name": item["schemeName"]} for item in data[:10]]
        except Exception as e:
            logger.warning(f"MFAPI search failed for query '{query}': {str(e)}")
        return []

    async def get_nav_history(self, scheme_id: str) -> List[Dict[str, float]]:
        if not str(scheme_id).isdigit():
            return []
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.get(f"{self.base_url}/{scheme_id}")
                if resp.status_code == 200:
                    data = resp.json()
                    raw_data = data.get("data", [])
                    result = []
                    for item in raw_data:
                        try:
                            d = datetime.strptime(item["date"], "%d-%m-%Y").strftime("%Y-%m-%d")
                            v = float(item["nav"])
                            result.append({"date": d, "nav": v})
                        except Exception:
                            continue
                    return result
        except Exception as e:
            logger.warning(f"MFAPI NAV history failed for scheme_id {scheme_id}: {str(e)}")
        return []
