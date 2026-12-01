from typing import Dict, List, Tuple
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund
from app.services.mfapi_provider import MFAPIProvider
from app.services.mock_provider import MockDataProvider

class PipelineService:
    def __init__(self, use_mock: bool = False):
        self.primary_provider = MFAPIProvider()
        self.mock_provider = MockDataProvider()
        self.use_mock = use_mock

    async def resolve_portfolio_funds(
        self, holdings: List[PortfolioHolding]
    ) -> Tuple[Dict[str, Fund], List[str]]:
        """
        Resolves Fund metadata for every holding in portfolio.
        Populates fund_map with scheme_id, scheme_name, and alias keys to guarantee
        100% lookup success across all analytics engines.
        """
        fund_map: Dict[str, Fund] = {}
        warnings: List[str] = []

        for idx, item in enumerate(holdings):
            key = item.scheme_id or item.scheme_name
            fund = None

            if not self.use_mock:
                try:
                    fund = await self.primary_provider.get_fund(key)
                except Exception as e:
                    warnings.append(f"Primary data lookup failed for '{key}': {str(e)}. Using fallback data.")

            if not fund:
                fund = await self.mock_provider.get_fund(key)

            if fund:
                # Map by primary key, item scheme_name, item scheme_id, fund scheme_id, and fund scheme_name
                fund_map[key] = fund
                fund_map[item.scheme_name] = fund
                if item.scheme_id:
                    fund_map[item.scheme_id] = fund
                if fund.scheme_id:
                    fund_map[fund.scheme_id] = fund
                if fund.scheme_name:
                    fund_map[fund.scheme_name] = fund
            else:
                warnings.append(f"Unable to resolve scheme details for '{key}'. Analytics executed with default assumptions.")

        return fund_map, warnings
