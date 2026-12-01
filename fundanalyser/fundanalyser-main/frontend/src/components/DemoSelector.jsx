import React from 'react';
import { Bookmark, ArrowRight } from 'lucide-react';

const DEMO_PORTFOLIOS = [
  {
    id: 1,
    name: "Aggressive Growth",
    tag: "High Equity",
    badgeColor: "bg-emerald-950/80 text-emerald-400 border-emerald-800",
    description: "28yo | Aggressive | Flexi Cap + Small Cap",
    profile: {
      investor_id: "demo_1",
      age: 28,
      risk_profile: "AGGRESSIVE",
      investment_goal: "WEALTH_CREATION",
      investment_horizon_years: 15,
      monthly_income: 150000
    },
    holdings: [
      { scheme_name: "Parag Parikh Flexi Cap Fund", scheme_id: "122639", invested_amount: 250000 },
      { scheme_name: "Axis Small Cap Fund", scheme_id: "120503", invested_amount: 150000 },
      { scheme_name: "Nippon India Small Cap Fund", scheme_id: "120594", invested_amount: 100000 }
    ]
  },
  {
    id: 2,
    name: "Risk Mismatch",
    tag: "Risk Flag",
    badgeColor: "bg-amber-950/80 text-amber-400 border-amber-800",
    description: "45yo Moderate holding 85% Small Cap",
    profile: {
      investor_id: "demo_2",
      age: 45,
      risk_profile: "MODERATE",
      investment_goal: "RETIREMENT",
      investment_horizon_years: 7,
      monthly_income: 200000
    },
    holdings: [
      { scheme_name: "Axis Small Cap Fund", scheme_id: "120503", invested_amount: 300000 },
      { scheme_name: "Nippon India Small Cap Fund", scheme_id: "120594", invested_amount: 250000 },
      { scheme_name: "HDFC Top 100 Fund", scheme_id: "119063", invested_amount: 100000 }
    ]
  },
  {
    id: 3,
    name: "Stock Overlap",
    tag: "Redundancy",
    badgeColor: "bg-blue-950/80 text-blue-400 border-blue-800",
    description: "High stock duplication across funds",
    profile: {
      investor_id: "demo_3",
      age: 35,
      risk_profile: "AGGRESSIVE",
      investment_goal: "WEALTH_CREATION",
      investment_horizon_years: 10
    },
    holdings: [
      { scheme_name: "HDFC Top 100 Fund", scheme_id: "119063", invested_amount: 200000 },
      { scheme_name: "SBI Bluechip Fund", scheme_id: "125497", invested_amount: 200000 },
      { scheme_name: "Parag Parikh Flexi Cap Fund", scheme_id: "122639", invested_amount: 200000 }
    ]
  },
  {
    id: 4,
    name: "High Concentration",
    tag: "HHI > 2500",
    badgeColor: "bg-purple-950/80 text-purple-400 border-purple-800",
    description: "80% portfolio weight in 1 scheme",
    profile: {
      investor_id: "demo_4",
      age: 40,
      risk_profile: "MODERATE",
      investment_goal: "WEALTH_CREATION",
      investment_horizon_years: 8
    },
    holdings: [
      { scheme_name: "Parag Parikh Flexi Cap Fund", scheme_id: "122639", invested_amount: 800000 },
      { scheme_name: "SBI Liquid Fund", scheme_id: "119598", invested_amount: 200000 }
    ]
  },
  {
    id: 5,
    name: "Well-Diversified",
    tag: "Balanced",
    badgeColor: "bg-teal-950/80 text-teal-400 border-teal-800",
    description: "Balanced Large, Small, Hybrid & Liquid",
    profile: {
      investor_id: "demo_5",
      age: 50,
      risk_profile: "MODERATE",
      investment_goal: "RETIREMENT",
      investment_horizon_years: 10
    },
    holdings: [
      { scheme_name: "HDFC Top 100 Fund", scheme_id: "119063", invested_amount: 300000 },
      { scheme_name: "ICICI Prudential Equity & Debt Fund", scheme_id: "119803", invested_amount: 300000 },
      { scheme_name: "Axis Small Cap Fund", scheme_id: "120503", invested_amount: 150000 },
      { scheme_name: "SBI Liquid Fund", scheme_id: "119598", invested_amount: 250000 }
    ]
  }
];

export default function DemoSelector({ onLoadDemo }) {
  return (
    <div className="fintech-card p-5 mb-8">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4 pb-3 border-b border-slate-800">
        <div className="flex items-center gap-2">
          <Bookmark className="w-4 h-4 text-blue-400" />
          <h2 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">Benchmark Portfolio Presets</h2>
        </div>
        <span className="text-xs text-slate-400">Click any preset to instantly populate profile & holdings</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-3">
        {DEMO_PORTFOLIOS.map((demo) => (
          <button
            key={demo.id}
            onClick={() => onLoadDemo(demo.profile, demo.holdings)}
            className="group flex flex-col text-left p-3.5 rounded-xl bg-slate-900/90 hover:bg-slate-800/80 border border-slate-800 hover:border-blue-500/40 transition-all duration-200"
          >
            <div className="flex items-center justify-between mb-1.5">
              <span className="text-xs font-semibold text-slate-200 group-hover:text-blue-400 transition-colors">
                {demo.name}
              </span>
              <span className={`text-[10px] px-1.5 py-0.5 rounded font-mono border ${demo.badgeColor}`}>
                {demo.tag}
              </span>
            </div>
            <p className="text-[11px] text-slate-400 group-hover:text-slate-300 leading-tight">
              {demo.description}
            </p>
          </button>
        ))}
      </div>
    </div>
  );
}
