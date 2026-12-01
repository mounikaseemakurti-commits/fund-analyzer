from typing import Dict, List
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund
from app.schemas.analytics import OverlapPair

def calculate_overlap_matrix(
    holdings: List[PortfolioHolding],
    fund_map: Dict[str, Fund]
) -> List[OverlapPair]:
    """
    Computes pairwise stock overlap (Jaccard and Weighted Overlap) across funds in portfolio.
    """
    unique_keys = list(dict.fromkeys([h.scheme_id or h.scheme_name for h in holdings]))
    overlap_pairs: List[OverlapPair] = []

    for i in range(len(unique_keys)):
        for j in range(i + 1, len(unique_keys)):
            key_a = unique_keys[i]
            key_b = unique_keys[j]

            fund_a = fund_map.get(key_a)
            fund_b = fund_map.get(key_b)

            if not fund_a or not fund_b:
                continue

            holdings_a = {h.security_name: h.weight_percentage for h in fund_a.holdings}
            holdings_b = {h.security_name: h.weight_percentage for h in fund_b.holdings}

            if not holdings_a or not holdings_b:
                continue

            set_a = set(holdings_a.keys())
            set_b = set(holdings_b.keys())

            intersection = set_a.intersection(set_b)
            union = set_a.union(set_b)

            jaccard = (len(intersection) / len(union)) * 100.0 if union else 0.0

            weighted_overlap = sum(
                min(holdings_a[stock], holdings_b[stock])
                for stock in intersection
            )

            overlapping_stocks = [
                {
                    "stock": stock,
                    "weight_in_fund_a": holdings_a[stock],
                    "weight_in_fund_b": holdings_b[stock],
                    "overlap_weight": round(min(holdings_a[stock], holdings_b[stock]), 2)
                }
                for stock in sorted(intersection, key=lambda s: min(holdings_a[s], holdings_b[s]), reverse=True)
            ]

            overlap_pairs.append(
                OverlapPair(
                    fund_a_id=fund_a.scheme_id,
                    fund_a_name=fund_a.scheme_name,
                    fund_b_id=fund_b.scheme_id,
                    fund_b_name=fund_b.scheme_name,
                    jaccard_overlap_percentage=round(jaccard, 2),
                    weighted_overlap_percentage=round(weighted_overlap, 2),
                    overlapping_stocks=overlapping_stocks
                )
            )

    overlap_pairs.sort(key=lambda x: x.weighted_overlap_percentage, reverse=True)
    return overlap_pairs
