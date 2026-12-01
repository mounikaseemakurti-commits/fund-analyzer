import React from 'react';
import { User, Shield, Target, Calendar } from 'lucide-react';

export default function InvestorProfileForm({ profile, onChange }) {
  const handleChange = (field, value) => {
    onChange({ ...profile, [field]: value });
  };

  return (
    <div className="fintech-card p-6 mb-6">
      <div className="flex items-center gap-2 mb-5 pb-3 border-b border-slate-800">
        <User className="w-4 h-4 text-blue-400" />
        <h3 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">1. Investor Profile Configuration</h3>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Age Input */}
        <div>
          <label className="block text-xs font-medium text-slate-300 mb-1.5 flex items-center justify-between">
            <span>Investor Age (Years)</span>
            <span className="text-[11px] text-slate-500 font-mono">18 - 100</span>
          </label>
          <input
            type="number"
            min="18"
            max="100"
            value={profile.age}
            onChange={(e) => {
              const val = e.target.value;
              handleChange('age', val === '' ? '' : Math.max(1, parseInt(val, 10) || 0));
            }}
            placeholder="e.g. 30"
            className="fintech-input w-full font-mono"
          />
        </div>

        {/* Risk Profile */}
        <div>
          <label className="block text-xs font-medium text-slate-300 mb-1.5">Risk Tolerance</label>
          <select
            value={profile.risk_profile}
            onChange={(e) => handleChange('risk_profile', e.target.value)}
            className="fintech-input w-full"
          >
            <option value="CONSERVATIVE">Conservative (Capital Safety)</option>
            <option value="MODERATE">Moderate (Balanced Risk)</option>
            <option value="AGGRESSIVE">Aggressive (High Growth)</option>
          </select>
        </div>

        {/* Primary Investment Goal */}
        <div>
          <label className="block text-xs font-medium text-slate-300 mb-1.5">Investment Goal</label>
          <select
            value={profile.investment_goal}
            onChange={(e) => handleChange('investment_goal', e.target.value)}
            className="fintech-input w-full"
          >
            <option value="WEALTH_CREATION">Wealth Creation</option>
            <option value="RETIREMENT">Retirement Corpus</option>
            <option value="CAPITAL_PRESERVATION">Capital Preservation</option>
            <option value="TAX_SAVING">Tax Saving (ELSS)</option>
            <option value="SHORT_TERM_SAFETY">Short Term Safety</option>
          </select>
        </div>

        {/* Horizon */}
        <div>
          <label className="block text-xs font-medium text-slate-300 mb-1.5 flex items-center justify-between">
            <span>Investment Horizon</span>
            <span className="text-[11px] text-slate-500 font-mono">1 - 50 Years</span>
          </label>
          <input
            type="number"
            min="1"
            max="50"
            value={profile.investment_horizon_years}
            onChange={(e) => {
              const val = e.target.value;
              handleChange('investment_horizon_years', val === '' ? '' : Math.max(1, parseInt(val, 10) || 0));
            }}
            placeholder="e.g. 10"
            className="fintech-input w-full font-mono"
          />
        </div>
      </div>
    </div>
  );
}
