import React, { useState, useEffect } from 'react';
import { ShieldCheck, AlertCircle, RefreshCw, Layers } from 'lucide-react';
import InvestorProfileForm from './components/InvestorProfileForm';
import PortfolioForm from './components/PortfolioForm';
import DemoSelector from './components/DemoSelector';
import AllocationChart from './components/AllocationChart';
import OverlapMatrix from './components/OverlapMatrix';
import RiskSummary from './components/RiskSummary';
import InsightCard from './components/InsightCard';
import { analyzePortfolio } from './services/api';

export default function App() {
  const [profile, setProfile] = useState({
    investor_id: "inv_user_01",
    age: 30,
    risk_profile: "AGGRESSIVE",
    investment_goal: "WEALTH_CREATION",
    investment_horizon_years: 10,
    monthly_income: 150000,
    liquidity_needs: "MEDIUM"
  });

  const [holdings, setHoldings] = useState([
    { scheme_name: "Parag Parikh Flexi Cap Fund", scheme_id: "122639", invested_amount: 250000 },
    { scheme_name: "Axis Small Cap Fund", scheme_id: "120503", invested_amount: 150000 },
    { scheme_name: "HDFC Top 100 Fund", scheme_id: "119063", invested_amount: 100000 }
  ]);

  const [response, setResponse] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleLoadDemo = (demoProfile, demoHoldings) => {
    setProfile(demoProfile);
    setHoldings(demoHoldings);
    setResponse(null);
    setError(null);
  };

  const handleAnalyze = async () => {
    setIsLoading(true);
    setError(null);

    try {
      const cleanProfile = {
        ...profile,
        age: parseInt(profile.age, 10) || 18,
        investment_horizon_years: parseInt(profile.investment_horizon_years, 10) || 5
      };
      const res = await analyzePortfolio(cleanProfile, holdings);
      setResponse(res);
    } catch (err) {
      setError(err.message || 'Failed to analyze portfolio');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    handleAnalyze();
  }, []);

  return (
    <div className="min-h-screen bg-[#0b0f19] text-slate-100 py-8 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto font-sans antialiased">
      {/* Top Navbar Header */}
      <header className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8 pb-5 border-b border-slate-800">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-blue-600/20 border border-blue-500/40 flex items-center justify-center">
            <ShieldCheck className="w-6 h-6 text-blue-400" />
          </div>
          <div>
            <h1 className="text-xl font-bold tracking-tight text-slate-100 flex items-center gap-2">
              FundWise <span className="text-xs px-2 py-0.5 rounded bg-blue-950 text-blue-400 border border-blue-800 font-mono font-semibold">Mutual Fund Portfolio Intelligence</span>
            </h1>
            <p className="text-xs text-slate-400">
              Deterministic Mutual Fund Analytics & Evidence-Backed Wealth Insights
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <span className="text-xs px-3 py-1.5 rounded-full bg-slate-900 border border-slate-800 text-slate-300 font-mono flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-emerald-400" />
            Deterministic Engine Active
          </span>
        </div>
      </header>

      {/* Preset Demo Portfolios */}
      <DemoSelector onLoadDemo={handleLoadDemo} />

      {/* Input Configuration Workspace */}
      <InvestorProfileForm profile={profile} onChange={setProfile} />
      <PortfolioForm holdings={holdings} onChange={setHoldings} onSubmit={handleAnalyze} isLoading={isLoading} />

      {/* Error Banner */}
      {error && (
        <div className="fintech-card p-5 mb-8 border-red-500/40 bg-red-950/20 text-red-300 flex items-center gap-3">
          <AlertCircle className="w-5 h-5 text-red-400 shrink-0" />
          <div>
            <h4 className="font-bold text-xs uppercase tracking-wider text-red-200">Analysis Error</h4>
            <p className="text-xs text-red-300">{error}</p>
          </div>
        </div>
      )}

      {/* Analysis Results Workspace */}
      {response && (
        <main className="space-y-8">
          {/* Key KPI Metrics Bar */}
          <div className="fintech-card p-6 grid grid-cols-1 sm:grid-cols-3 gap-6 border-slate-800">
            <div>
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-1">Total Invested Amount</span>
              <span className="text-2xl font-extrabold text-slate-100 font-mono">₹{response.portfolio_summary.total_invested_amount.toLocaleString('en-IN')}</span>
            </div>
            <div>
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-1">Total Market Value</span>
              <span className="text-2xl font-extrabold text-blue-400 font-mono">₹{response.portfolio_summary.total_current_value.toLocaleString('en-IN')}</span>
            </div>
            <div>
              <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-1">Active Schemes</span>
              <span className="text-2xl font-extrabold text-slate-100 font-mono">{response.portfolio_summary.number_of_funds} Funds</span>
            </div>
          </div>

          {/* Asset & Category Allocation Distributions */}
          <AllocationChart
            assetAllocation={response.analytics.asset_allocation}
            categoryAllocation={response.analytics.category_allocation}
          />

          {/* Concentration, Suitability & Anomaly Risk Indicators */}
          <RiskSummary
            concentration={response.analytics.concentration}
            suitability={response.analytics.suitability}
            anomalies={response.analytics.anomalies}
          />

          {/* Stock Overlap Matrix */}
          <OverlapMatrix overlapMatrix={response.analytics.overlap_matrix} />

          {/* Prioritized Insights */}
          <section className="fintech-card p-6">
            <div className="flex items-center justify-between mb-6 pb-3 border-b border-slate-800">
              <div>
                <h2 className="text-base font-bold text-slate-100 uppercase tracking-wider">Prioritised Portfolio Insights</h2>
                <p className="text-xs text-slate-400 mt-0.5">Ranked by risk severity, financial impact, and evidence confidence</p>
              </div>
              <span className="text-xs font-bold font-mono text-blue-400 bg-slate-900 px-3 py-1.5 rounded-lg border border-slate-800">
                {response.insights.length} Actionable Insights
              </span>
            </div>

            <div className="space-y-4">
              {response.insights.map((insight, idx) => (
                <InsightCard key={insight.insight_id || idx} insight={insight} />
              ))}
            </div>
          </section>
        </main>
      )}

      {/* Footer */}
      <footer className="mt-16 text-center text-xs text-slate-500 border-t border-slate-900 pt-6 font-mono">
        FundWise — Mutual Fund Portfolio Intelligence Engine
      </footer>
    </div>
  );
}
