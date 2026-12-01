from datetime import date
from typing import Dict, List, Optional
from app.schemas.fund import Fund, FundHolding, AssetCategoryEnum

ENRICHED_FUNDS_DB: Dict[str, Dict] = {
    "122639": {
        "scheme_id": "122639",
        "scheme_name": "Parag Parikh Flexi Cap Fund - Direct Plan - Growth",
        "amc_name": "PPFAS Mutual Fund",
        "category": AssetCategoryEnum.EQUITY,
        "subcategory": "Flexi Cap",
        "nav": 74.85,
        "nav_date": date(2026, 8, 10),
        "benchmark": "NIFTY 500 TRI",
        "expense_ratio": 0.58,
        "aum_crores": 62500.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "HDFC Bank Ltd", "weight_percentage": 7.8, "sector": "Financial Services"},
            {"security_name": "Bajaj Holdings & Investment", "weight_percentage": 6.5, "sector": "Financial Services"},
            {"security_name": "Power Grid Corporation of India", "weight_percentage": 5.9, "sector": "Power"},
            {"security_name": "ITC Ltd", "weight_percentage": 5.4, "sector": "Consumer Goods"},
            {"security_name": "Alphabet Inc (Google)", "weight_percentage": 4.8, "sector": "Technology"},
            {"security_name": "Microsoft Corporation", "weight_percentage": 4.5, "sector": "Technology"},
            {"security_name": "ICICI Bank Ltd", "weight_percentage": 4.2, "sector": "Financial Services"},
            {"security_name": "Coal India Ltd", "weight_percentage": 3.9, "sector": "Metals & Mining"},
            {"security_name": "Maruti Suzuki India Ltd", "weight_percentage": 3.2, "sector": "Automobile"}
        ]
    },
    "119063": {
        "scheme_id": "119063",
        "scheme_name": "HDFC Top 100 Fund - Direct Plan - Growth",
        "amc_name": "HDFC Mutual Fund",
        "category": AssetCategoryEnum.EQUITY,
        "subcategory": "Large Cap",
        "nav": 1120.40,
        "nav_date": date(2026, 8, 10),
        "benchmark": "NIFTY 100 TRI",
        "expense_ratio": 1.05,
        "aum_crores": 31200.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "ICICI Bank Ltd", "weight_percentage": 9.4, "sector": "Financial Services"},
            {"security_name": "HDFC Bank Ltd", "weight_percentage": 9.1, "sector": "Financial Services"},
            {"security_name": "Reliance Industries Ltd", "weight_percentage": 8.2, "sector": "Energy"},
            {"security_name": "Larsen & Toubro Ltd", "weight_percentage": 6.1, "sector": "Construction"},
            {"security_name": "Infosys Ltd", "weight_percentage": 5.8, "sector": "Technology"},
            {"security_name": "ITC Ltd", "weight_percentage": 4.5, "sector": "Consumer Goods"},
            {"security_name": "Axis Bank Ltd", "weight_percentage": 4.1, "sector": "Financial Services"},
            {"security_name": "NTPC Ltd", "weight_percentage": 3.6, "sector": "Power"}
        ]
    },
    "120503": {
        "scheme_id": "120503",
        "scheme_name": "Axis Small Cap Fund - Direct Plan - Growth",
        "amc_name": "Axis Mutual Fund",
        "category": AssetCategoryEnum.EQUITY,
        "subcategory": "Small Cap",
        "nav": 98.60,
        "nav_date": date(2026, 8, 10),
        "benchmark": "NIFTY Smallcap 250 TRI",
        "expense_ratio": 0.55,
        "aum_crores": 21500.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "Narayana Hrudayalaya Ltd", "weight_percentage": 4.2, "sector": "Healthcare"},
            {"security_name": "PNC Infratech Ltd", "weight_percentage": 3.8, "sector": "Construction"},
            {"security_name": "Brigade Enterprises Ltd", "weight_percentage": 3.5, "sector": "Realty"},
            {"security_name": "Krishna Institute of Medical Sciences", "weight_percentage": 3.2, "sector": "Healthcare"},
            {"security_name": "CCL Products India Ltd", "weight_percentage": 3.0, "sector": "Consumer Goods"},
            {"security_name": "Cholamandalam Financial Holdings", "weight_percentage": 2.9, "sector": "Financial Services"},
            {"security_name": "Blue Star Ltd", "weight_percentage": 2.8, "sector": "Capital Goods"}
        ]
    },
    "125497": {
        "scheme_id": "125497",
        "scheme_name": "SBI Bluechip Fund - Direct Plan - Growth",
        "amc_name": "SBI Mutual Fund",
        "category": AssetCategoryEnum.EQUITY,
        "subcategory": "Large Cap",
        "nav": 86.20,
        "nav_date": date(2026, 8, 10),
        "benchmark": "S&P BSE 100 TRI",
        "expense_ratio": 0.88,
        "aum_crores": 45800.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "HDFC Bank Ltd", "weight_percentage": 8.9, "sector": "Financial Services"},
            {"security_name": "ICICI Bank Ltd", "weight_percentage": 8.5, "sector": "Financial Services"},
            {"security_name": "Larsen & Toubro Ltd", "weight_percentage": 6.8, "sector": "Construction"},
            {"security_name": "Reliance Industries Ltd", "weight_percentage": 6.2, "sector": "Energy"},
            {"security_name": "ITC Ltd", "weight_percentage": 5.1, "sector": "Consumer Goods"},
            {"security_name": "Infosys Ltd", "weight_percentage": 4.9, "sector": "Technology"},
            {"security_name": "State Bank of India", "weight_percentage": 4.1, "sector": "Financial Services"}
        ]
    },
    "120594": {
        "scheme_id": "120594",
        "scheme_name": "Nippon India Small Cap Fund - Direct Plan - Growth",
        "amc_name": "Nippon India Mutual Fund",
        "category": AssetCategoryEnum.EQUITY,
        "subcategory": "Small Cap",
        "nav": 165.30,
        "nav_date": date(2026, 8, 10),
        "benchmark": "NIFTY Smallcap 250 TRI",
        "expense_ratio": 0.67,
        "aum_crores": 51000.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "Tube Investments of India Ltd", "weight_percentage": 3.9, "sector": "Auto Ancillaries"},
            {"security_name": "HDFC Bank Ltd", "weight_percentage": 3.1, "sector": "Financial Services"},
            {"security_name": "Kirloskar Oil Engines Ltd", "weight_percentage": 2.8, "sector": "Capital Goods"},
            {"security_name": "Apar Industries Ltd", "weight_percentage": 2.7, "sector": "Capital Goods"},
            {"security_name": "PNC Infratech Ltd", "weight_percentage": 2.5, "sector": "Construction"},
            {"security_name": "Multi Commodity Exchange of India", "weight_percentage": 2.4, "sector": "Financial Services"}
        ]
    },
    "119803": {
        "scheme_id": "119803",
        "scheme_name": "ICICI Prudential Equity & Debt Fund - Direct Plan - Growth",
        "amc_name": "ICICI Prudential Mutual Fund",
        "category": AssetCategoryEnum.HYBRID,
        "subcategory": "Aggressive Hybrid",
        "nav": 310.50,
        "nav_date": date(2026, 8, 10),
        "benchmark": "CRISIL Hybrid 35+65 Aggressive Index",
        "expense_ratio": 1.12,
        "aum_crores": 35400.0,
        "risk_rating": "Very High",
        "holdings": [
            {"security_name": "ICICI Bank Ltd", "weight_percentage": 7.2, "sector": "Financial Services"},
            {"security_name": "NTPC Ltd", "weight_percentage": 5.8, "sector": "Power"},
            {"security_name": "Bharti Airtel Ltd", "weight_percentage": 4.9, "sector": "Telecom"},
            {"security_name": "7.18% GOI 2033 (Govt Bond)", "weight_percentage": 15.0, "sector": "Sovereign Debt"},
            {"security_name": "7.26% GOI 2032 (Govt Bond)", "weight_percentage": 10.0, "sector": "Sovereign Debt"}
        ]
    },
    "119598": {
        "scheme_id": "119598",
        "scheme_name": "SBI Liquid Fund - Direct Plan - Growth",
        "amc_name": "SBI Mutual Fund",
        "category": AssetCategoryEnum.DEBT,
        "subcategory": "Liquid",
        "nav": 3650.20,
        "nav_date": date(2026, 8, 10),
        "benchmark": "CRISIL Liquid Debt Index",
        "expense_ratio": 0.18,
        "aum_crores": 58900.0,
        "risk_rating": "Low to Moderate",
        "holdings": [
            {"security_name": "91 Day Treasury Bill", "weight_percentage": 25.0, "sector": "Sovereign Debt"},
            {"security_name": "182 Day Treasury Bill", "weight_percentage": 20.0, "sector": "Sovereign Debt"},
            {"security_name": "HDFC Bank Commercial Paper", "weight_percentage": 15.0, "sector": "Corporate Debt"}
        ]
    }
}

class EnrichedHoldingProvider:
    @staticmethod
    def get_fund_by_id(scheme_id: str) -> Optional[Fund]:
        data = ENRICHED_FUNDS_DB.get(str(scheme_id))
        if not data:
            return None
        
        holdings = [
            FundHolding(
                fund_id=data["scheme_id"],
                security_name=h["security_name"],
                weight_percentage=h["weight_percentage"],
                sector=h.get("sector")
            )
            for h in data["holdings"]
        ]
        
        return Fund(
            scheme_id=data["scheme_id"],
            scheme_name=data["scheme_name"],
            amc_name=data["amc_name"],
            category=data["category"],
            subcategory=data["subcategory"],
            nav=data["nav"],
            nav_date=data["nav_date"],
            benchmark=data.get("benchmark"),
            expense_ratio=data.get("expense_ratio"),
            aum_crores=data.get("aum_crores"),
            risk_rating=data.get("risk_rating"),
            holdings=holdings
        )

    @staticmethod
    def find_by_name(scheme_name: str) -> Optional[Fund]:
        name_lower = scheme_name.lower().strip()
        for fund_data in ENRICHED_FUNDS_DB.values():
            if name_lower in fund_data["scheme_name"].lower() or fund_data["scheme_name"].lower() in name_lower:
                return EnrichedHoldingProvider.get_fund_by_id(fund_data["scheme_id"])
        return None
