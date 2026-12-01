from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from app.schemas.fund import Fund

class DataProviderInterface(ABC):
    
    @abstractmethod
    async def get_fund(self, scheme_id_or_name: str) -> Optional[Fund]:
        """Fetch normalized Fund model by scheme ID or scheme name."""
        pass
        
    @abstractmethod
    async def search_funds(self, query: str) -> List[Dict[str, str]]:
        """Search available schemes by query string."""
        pass

    @abstractmethod
    async def get_nav_history(self, scheme_id: str) -> List[Dict[str, float]]:
        """Fetch daily NAV history [{date: 'YYYY-MM-DD', nav: float}]."""
        pass
