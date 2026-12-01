import React from 'react';
import { Plus, Trash2, PieChart, ArrowRight } from 'lucide-react';

const PRESET_FUNDS = [
  { id: "122639", name: "Parag Parikh Flexi Cap Fund - Direct Growth" },
  { id: "119063", name: "HDFC Top 100 Fund - Direct Growth" },
  { id: "120503", name: "Axis Small Cap Fund - Direct Growth" },
  { id: "125497", name: "SBI Bluechip Fund - Direct Growth" },
  { id: "120594", name: "Nippon India Small Cap Fund - Direct Growth" },
  { id: "119803", name: "ICICI Prudential Equity & Debt Fund - Direct Growth" },
  { id: "119598", name: "SBI Liquid Fund - Direct Growth" }
];

export default function PortfolioForm({ holdings, onChange, onSubmit, isLoading }) {
  const handleAddRow = () => {
    onChange([
      ...holdings,
      { scheme_name: "HDFC Top 100 Fund", scheme_id: "119063", invested_amount: 100000 }
    ]);
  };

  const handleRemoveRow = (index) => {
    if (holdings.length <= 1) return;
    const next = holdings.filter((_, i) => i !== index);
    onChange(next);
  };

  const handleHoldingChange = (index, field, value) => {
    const next = [...holdings];
    if (field === 'scheme_select') {
      const selected = PRESET_FUNDS.find(f => f.id === value);
      if (selected) {
        next[index].scheme_id = selected.id;
        next[index].scheme_name = selected.name;
      }
    } else {
      next[index][field] = field === 'invested_amount' ? (parseFloat(value) || 0) : value;
    }
    onChange(next);
  };

  const totalInvested = holdings.reduce((sum, h) => sum + (parseFloat(h.invested_amount) || 0), 0);

  return (
    <div className="fintech-card p-6 mb-8">
      <div className="flex items-center justify-between mb-5 pb-3 border-b border-slate-800">
        <div className="flex items-center gap-2">
          <PieChart className="w-4 h-4 text-blue-400" />
          <h3 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">2. Mutual Fund Holdings</h3>
        </div>
        <div className="text-right">
          <span className="text-xs text-slate-400">Total Portfolio Allocation: </span>
          <span className="text-sm font-extrabold text-blue-400 font-mono">₹{totalInvested.toLocaleString('en-IN')}</span>
        </div>
      </div>

      <div className="space-y-3 mb-6">
        {holdings.map((h, idx) => (
          <div key={idx} className="grid grid-cols-1 md:grid-cols-12 gap-3 items-center p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div className="md:col-span-7">
              <label className="block text-[11px] font-medium text-slate-400 mb-1">Mutual Fund Scheme</label>
              <select
                value={h.scheme_id || ""}
                onChange={(e) => handleHoldingChange(idx, 'scheme_select', e.target.value)}
                className="fintech-input w-full font-medium"
              >
                {PRESET_FUNDS.map(pf => (
                  <option key={pf.id} value={pf.id}>{pf.name}</option>
                ))}
              </select>
            </div>

            <div className="md:col-span-4">
              <label className="block text-[11px] font-medium text-slate-400 mb-1">Invested Amount (₹)</label>
              <input
                type="number"
                min="1000"
                step="5000"
                value={h.invested_amount}
                onChange={(e) => handleHoldingChange(idx, 'invested_amount', e.target.value)}
                className="fintech-input w-full font-mono font-semibold"
              />
            </div>

            <div className="md:col-span-1 flex items-end justify-end pt-5">
              <button
                type="button"
                onClick={() => handleRemoveRow(idx)}
                disabled={holdings.length <= 1}
                className="p-2 text-slate-500 hover:text-red-400 disabled:opacity-30 transition-colors"
                title="Remove scheme"
              >
                <Trash2 className="w-4 h-4" />
              </button>
            </div>
          </div>
        ))}
      </div>

      <div className="flex flex-col sm:flex-row items-center justify-between gap-4 pt-2">
        <button
          type="button"
          onClick={handleAddRow}
          className="w-full sm:w-auto flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 transition-all"
        >
          <Plus className="w-4 h-4 text-blue-400" />
          Add Scheme
        </button>

        <button
          type="button"
          onClick={onSubmit}
          disabled={isLoading}
          className="w-full sm:w-auto flex items-center justify-center gap-2 px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-500 text-sm font-bold text-white shadow-md shadow-blue-900/30 disabled:opacity-50 transition-all"
        >
          {isLoading ? 'Processing Analytics...' : 'Run Portfolio Intelligence Analysis'}
          <ArrowRight className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
}
