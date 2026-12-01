from datetime import date
from typing import Dict, List, Optional
from app.schemas.fund import Fund, FundHolding, AssetCategoryEnum
from app.services.data_provider import DataProviderInterface
from app.services.enriched_provider import EnrichedHoldingProvider

class MockDataProvider(DataProviderInterface):
    async def get_fund(self, scheme_id_or_name: str) -> Optional[Fund]:
        fund = EnrichedHoldingProvider.get_fund_by_id(scheme_id_or_name) or EnrichedHoldingProvider.find_by_name(scheme_id_or_name)
        if fund:
            return fund
        
        # Synthetic fallback fund if unrecognized
        return Fund(
            scheme_id="mock_999",
            scheme_name=scheme_id_or_name if len(scheme_id_or_name) > 3 else "Generic Indian Equity Fund",
            amc_name="Generic AMC",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Flexi Cap",
            nav=50.0,
            nav_date=date(2026, 8, 10),
            benchmark="NIFTY 50 TRI",
            expense_ratio=1.0,
            aum_crores=1000.0,
            risk_rating="High",
            holdings=[
                FundHolding(fund_id="mock_999", security_name="HDFC Bank Ltd", weight_percentage=8.0, sector="Financial Services"),
                FundHolding(fund_id="mock_999", security_name="Reliance Industries Ltd", weight_percentage=7.0, sector="Energy"),
                FundHolding(fund_id="mock_999", security_name="Infosys Ltd", weight_percentage=6.0, sector="Technology")
            ]
        )

    async def search_funds(self, query: str) -> List[Dict[str, str]]:
        return [
            {"scheme_id": "122639", "scheme_name": "Parag Parikh Flexi Cap Fund - Direct Plan - Growth"},
            {"scheme_id": "119063", "scheme_name": "HDFC Top 100 Fund - Direct Plan - Growth"},
            {"scheme_id": "120503", "scheme_name": "Axis Small Cap Fund - Direct Plan - Growth"},
            {"scheme_id": "125497", "scheme_name": "SBI Bluechip Fund - Direct Plan - Growth"},
            {"scheme_id": "120594", "scheme_name": "Nippon India Small Cap Fund - Direct Plan - Growth"},
            {"scheme_id": "119803", "scheme_name": "ICICI Prudential Equity & Debt Fund - Direct Plan - Growth"},
            {"scheme_id": "119598", "scheme_name": "SBI Liquid Fund - Direct Plan - Growth"}
        ]

    async def get_nav_history(self, scheme_id: str) -> List[Dict[str, float]]:
        # Generates a synthetic 3-year NAV history (750 days) with realistic drift
        navs = []
        base_nav = 100.0
        for i in range(750, 0, -1):
            # Simulated upward trend with slight volatility
            day_nav = base_nav * (1.0 + (750 - i) * 0.0004 + ((i % 17) - 8) * 0.002)
            navs.append({"date": f"2023-01-{(i % 28) + 1:02d}", "nav": round(day_nav, 2)})
        return navs
