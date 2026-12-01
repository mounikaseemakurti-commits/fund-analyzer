class PortfolioIntelligenceError(Exception):
    """Base exception for Portfolio Intelligence System."""
    pass

class InvalidInputError(PortfolioIntelligenceError):
    """Raised when input validation fails."""
    pass

class DataProviderError(PortfolioIntelligenceError):
    """Raised when external data fetching fails."""
    pass

class AnalyticsError(PortfolioIntelligenceError):
    """Raised when analytics calculations fail."""
    pass

class EvidenceValidationError(PortfolioIntelligenceError):
    """Raised when evidence verification fails."""
    pass

class LLMProviderError(PortfolioIntelligenceError):
    """Raised when LLM calls fail or return unparsable response."""
    pass
