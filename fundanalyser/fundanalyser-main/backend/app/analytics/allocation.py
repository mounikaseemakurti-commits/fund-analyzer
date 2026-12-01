from typing import Dict, List, Tuple
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund, AssetCategoryEnum
from app.schemas.analytics import AssetAllocationItem, CategoryAllocationItem

def calculate_allocations(
    holdings: List[PortfolioHolding],
    fund_map: Dict[str, Fund]
) -> Tuple[float, List[AssetAllocationItem], List[CategoryAllocationItem]]:
    """
    Computes total portfolio value, asset allocation, and subcategory allocation.
    Correctly respects current_value = 0.0 without treating 0.0 as a missing field.
    """
    total_val = sum(
        h.current_value if h.current_value is not None else h.invested_amount
        for h in holdings
    )
    
    if total_val <= 0:
        total_val = 1.0

    asset_totals: Dict[str, float] = {
        AssetCategoryEnum.EQUITY.value: 0.0,
        AssetCategoryEnum.DEBT.value: 0.0,
        AssetCategoryEnum.HYBRID.value: 0.0,
        AssetCategoryEnum.COMMODITY.value: 0.0,
        AssetCategoryEnum.LIQUID.value: 0.0,
        AssetCategoryEnum.OTHER.value: 0.0,
    }
    
    category_totals: Dict[str, float] = {}

    for h in holdings:
        val = h.current_value if h.current_value is not None else h.invested_amount
        key = h.scheme_id or h.scheme_name
        fund = fund_map.get(key) or fund_map.get(h.scheme_name) or fund_map.get(h.scheme_id or "")

        asset_cat = fund.category.value if fund else AssetCategoryEnum.EQUITY.value
        subcat = fund.subcategory if fund else "Equity Scheme"

        asset_totals[asset_cat] = asset_totals.get(asset_cat, 0.0) + val
        category_totals[subcat] = category_totals.get(subcat, 0.0) + val

    asset_allocation = [
        AssetAllocationItem(
            category=cat,
            amount=round(amt, 2),
            weight_percentage=round((amt / total_val) * 100.0, 2)
        )
        for cat, amt in asset_totals.items()
        if amt > 0
    ]

    category_allocation = [
        CategoryAllocationItem(
            subcategory=subcat,
            amount=round(amt, 2),
            weight_percentage=round((amt / total_val) * 100.0, 2)
        )
        for subcat, amt in category_totals.items()
        if amt > 0
    ]

    # Sort descending by weight
    asset_allocation.sort(key=lambda x: x.weight_percentage, reverse=True)
    category_allocation.sort(key=lambda x: x.weight_percentage, reverse=True)

    return round(total_val, 2), asset_allocation, category_allocation
