const API_BASE = '/api/v1';

export async function analyzePortfolio(investorProfile, holdings) {
  try {
    const response = await fetch(`${API_BASE}/portfolio/analyze`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        investor_profile: investorProfile,
        holdings: holdings,
      }),
    });

    if (!response.ok) {
      const err = await response.json();
      throw new Error(err.detail || 'Failed to analyze portfolio');
    }

    return await response.json();
  } catch (error) {
    console.error("API Error:", error);
    throw error;
  }
}

export async function searchFunds(query) {
  try {
    const response = await fetch(`${API_BASE}/funds/search?q=${encodeURIComponent(query)}`);
    if (!response.ok) return [];
    return await response.json();
  } catch {
    return [];
  }
}
