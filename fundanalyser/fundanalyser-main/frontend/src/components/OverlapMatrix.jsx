import React, { useState } from 'react';
import { ChevronDown, ChevronUp, AlertCircle, Layers } from 'lucide-react';

export default function OverlapMatrix({ overlapMatrix }) {
  const [expandedIndex, setExpandedIndex] = useState(null);

  if (!overlapMatrix || overlapMatrix.length === 0) {
    return (
      <div className="fintech-card p-6 mb-8 text-center py-8 text-slate-400">
        <AlertCircle className="w-6 h-6 text-slate-500 mx-auto mb-2" />
        <p className="text-xs">No pairwise security stock overlap detected across holdings.</p>
      </div>
    );
  }

  return (
    <div className="fintech-card p-6 mb-8">
      <div className="flex items-center justify-between mb-5 pb-3 border-b border-slate-800">
        <div>
          <h4 className="text-sm font-semibold text-slate-200 uppercase tracking-wider">Fund Stock Overlap Matrix</h4>
          <p className="text-xs text-slate-400 mt-0.5">Pairwise weighted overlap based on monthly SEBI AMC stock disclosures</p>
        </div>
        <span className="text-xs px-2.5 py-1 bg-slate-900 border border-slate-800 text-blue-400 font-mono rounded-lg">
          {overlapMatrix.length} Pairwise Checks
        </span>
      </div>

      <div className="space-y-3">
        {overlapMatrix.map((pair, idx) => {
          const isHigh = pair.weighted_overlap_percentage >= 20.0;
          const isExpanded = expandedIndex === idx;

          return (
            <div
              key={idx}
              className={`rounded-xl border transition-all ${
                isHigh ? 'bg-amber-950/20 border-amber-800/60' : 'bg-slate-900/60 border-slate-800'
              }`}
            >
              <div
                onClick={() => setExpandedIndex(isExpanded ? null : idx)}
                className="flex items-center justify-between p-4 cursor-pointer"
              >
                <div className="flex-1 pr-4">
                  <div className="flex items-center gap-2 mb-1">
                    <span className="text-xs font-bold text-slate-100">{pair.fund_a_name}</span>
                    <span className="text-[11px] text-slate-500 font-mono">vs</span>
                    <span className="text-xs font-bold text-slate-100">{pair.fund_b_name}</span>
                  </div>
                  <span className="text-[11px] text-slate-400 font-mono">
                    Jaccard Similarity: {pair.jaccard_overlap_percentage}%
                  </span>
                </div>

                <div className="flex items-center gap-4">
                  <div className="text-right">
                    <span className={`text-sm font-extrabold font-mono ${isHigh ? 'text-amber-400' : 'text-blue-400'}`}>
                      {pair.weighted_overlap_percentage}% Overlap
                    </span>
                    {isHigh && (
                      <span className="block text-[10px] text-amber-400 font-semibold uppercase tracking-wider">
                        High Stock Redundancy
                      </span>
                    )}
                  </div>
                  {isExpanded ? <ChevronUp className="w-4 h-4 text-slate-400" /> : <ChevronDown className="w-4 h-4 text-slate-400" />}
                </div>
              </div>

              {isExpanded && pair.overlapping_stocks.length > 0 && (
                <div className="px-4 pb-4 border-t border-slate-800/80 pt-3">
                  <span className="text-[11px] font-semibold text-slate-300 mb-2 block uppercase tracking-wider">
                    Overlapping Securities ({pair.overlapping_stocks.length} Companies):
                  </span>
                  <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2">
                    {pair.overlapping_stocks.map((s, sIdx) => (
                      <div key={sIdx} className="p-2.5 rounded-lg bg-slate-950 border border-slate-800 text-xs">
                        <div className="font-semibold text-slate-200 truncate">{s.stock}</div>
                        <div className="text-[11px] text-slate-400 mt-1 flex justify-between font-mono">
                          <span>Min Overlap: <strong className="text-blue-400">{s.overlap_weight}%</strong></span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
