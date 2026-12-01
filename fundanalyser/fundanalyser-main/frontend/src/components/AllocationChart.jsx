import React from 'react';
import { Layers, PieChart } from 'lucide-react';

const CATEGORY_COLORS = {
  EQUITY: 'bg-emerald-500',
  DEBT: 'bg-blue-500',
  HYBRID: 'bg-indigo-500',
  COMMODITY: 'bg-amber-500',
  LIQUID: 'bg-teal-500',
  OTHER: 'bg-slate-500'
};

export default function AllocationChart({ assetAllocation, categoryAllocation }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
      {/* Asset Class Allocation */}
      <div className="fintech-card p-6">
        <div className="flex items-center gap-2 mb-5 pb-3 border-b border-slate-800">
          <Layers className="w-4 h-4 text-emerald-400" />
          <h4 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">Asset Class Allocation</h4>
        </div>

        <div className="space-y-4">
          {assetAllocation.map((item) => (
            <div key={item.category} className="space-y-1.5">
              <div className="flex justify-between text-xs font-medium">
                <span className="text-slate-300">{item.category}</span>
                <span className="font-mono text-slate-100 font-bold">
                  ₹{item.amount.toLocaleString('en-IN')} <span className="text-slate-400">({item.weight_percentage}%)</span>
                </span>
              </div>
              <div className="w-full h-2.5 bg-slate-900 rounded-full overflow-hidden p-0.5 border border-slate-800">
                <div
                  className={`h-full rounded-full ${CATEGORY_COLORS[item.category] || 'bg-blue-500'} transition-all duration-500`}
                  style={{ width: `${Math.min(100, Math.max(2, item.weight_percentage))}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Category Sub-Distribution */}
      <div className="fintech-card p-6">
        <div className="flex items-center gap-2 mb-5 pb-3 border-b border-slate-800">
          <PieChart className="w-4 h-4 text-blue-400" />
          <h4 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">SEBI Category Sub-Distribution</h4>
        </div>

        <div className="space-y-4">
          {categoryAllocation.map((item) => (
            <div key={item.subcategory} className="space-y-1.5">
              <div className="flex justify-between text-xs font-medium">
                <span className="text-slate-300">{item.subcategory}</span>
                <span className="font-mono text-slate-100 font-bold">
                  ₹{item.amount.toLocaleString('en-IN')} <span className="text-slate-400">({item.weight_percentage}%)</span>
                </span>
              </div>
              <div className="w-full h-2.5 bg-slate-900 rounded-full overflow-hidden p-0.5 border border-slate-800">
                <div
                  className="h-full rounded-full bg-blue-500 transition-all duration-500"
                  style={{ width: `${Math.min(100, Math.max(2, item.weight_percentage))}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
