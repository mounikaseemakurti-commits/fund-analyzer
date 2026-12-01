import React from 'react';
import { ShieldCheck, ShieldAlert, Activity, AlertTriangle } from 'lucide-react';

export default function RiskSummary({ concentration, suitability, anomalies }) {
  const isConcentrated = concentration.status === 'HIGH_CONCENTRATION';

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
      {/* Concentration HHI Card */}
      <div className="fintech-card p-5">
        <div className="flex items-center justify-between mb-3">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Herfindahl Index (HHI)</span>
          <Activity className="w-4 h-4 text-blue-400" />
        </div>
        <div className="text-2xl font-extrabold text-slate-100 font-mono mb-2">
          {concentration.hhi_index}
        </div>
        <div className="flex items-center gap-2 mb-2">
          <span className={`text-[11px] px-2.5 py-0.5 rounded-full font-semibold font-mono ${
            isConcentrated ? 'bg-red-950/80 text-red-400 border border-red-800' : 'bg-emerald-950/80 text-emerald-400 border border-emerald-800'
          }`}>
            {concentration.status.replace('_', ' ')}
          </span>
        </div>
        <p className="text-[11px] text-slate-400">
          Top Fund Weight: <strong className="text-slate-200">{concentration.top_fund_name} ({concentration.top_fund_weight}%)</strong>
        </p>
      </div>

      {/* Investor Suitability Card */}
      <div className="fintech-card p-5">
        <div className="flex items-center justify-between mb-3">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Risk Profile Alignment</span>
          {suitability.is_suitable ? <ShieldCheck className="w-4 h-4 text-emerald-400" /> : <ShieldAlert className="w-4 h-4 text-amber-400" />}
        </div>
        <div className="text-2xl font-extrabold text-slate-100 font-mono mb-1">
          {suitability.equity_weight_pct}% Equity
        </div>
        <div className="text-xs text-slate-400 mb-2">
          Target Exposure: <strong className="text-blue-400 font-mono">{suitability.recommended_equity_pct}%</strong>
        </div>
        <p className="text-[11px] text-slate-300 leading-tight line-clamp-2">
          {suitability.summary}
        </p>
      </div>

      {/* Anomaly Card */}
      <div className="fintech-card p-5">
        <div className="flex items-center justify-between mb-3">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Portfolio Anomalies</span>
          <AlertTriangle className="w-4 h-4 text-amber-400" />
        </div>
        <div className="text-2xl font-extrabold text-slate-100 font-mono mb-1">
          {anomalies.length} Flagged
        </div>
        <p className="text-[11px] text-slate-400 leading-tight">
          {anomalies.length === 0 ? 'No expense ratio or fund count anomalies detected' : anomalies[0].description}
        </p>
      </div>
    </div>
  );
}
