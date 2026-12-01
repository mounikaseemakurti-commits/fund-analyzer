import React, { useState } from 'react';
import { ChevronDown, ChevronUp, Database, Award, ArrowUpRight } from 'lucide-react';

const PRIORITY_STYLES = {
  HIGH: 'bg-red-950/80 text-red-400 border-red-800',
  MEDIUM: 'bg-amber-950/80 text-amber-400 border-amber-800',
  LOW: 'bg-blue-950/80 text-blue-400 border-blue-800',
};

export default function InsightCard({ insight }) {
  const [showEvidence, setShowEvidence] = useState(false);

  return (
    <div className="fintech-card p-6 mb-4">
      <div className="flex items-start justify-between gap-4 mb-3">
        <div className="flex items-center gap-2">
          <span className={`text-[10px] font-extrabold px-2.5 py-1 rounded border uppercase font-mono tracking-wider ${PRIORITY_STYLES[insight.priority]}`}>
            {insight.priority} PRIORITY
          </span>
          <span className="text-[11px] font-medium text-slate-400 px-2 py-0.5 rounded bg-slate-900 border border-slate-800">
            {insight.category}
          </span>
        </div>
        <div className="flex items-center gap-1 text-[11px] text-emerald-400 font-mono font-semibold bg-emerald-950/40 px-2.5 py-1 rounded border border-emerald-800/50">
          <Award className="w-3.5 h-3.5" />
          <span>{Math.round(insight.confidence * 100)}% Confidence</span>
        </div>
      </div>

      <h3 className="text-base font-bold text-slate-100 mb-3 leading-snug">
        {insight.title}
      </h3>

      <div className="space-y-3 mb-4 text-xs">
        <div>
          <strong className="text-slate-400 uppercase tracking-wider text-[10px] block mb-1">Observed Finding</strong>
          <p className="bg-slate-900 p-3 rounded-xl border border-slate-800 text-slate-200 leading-relaxed font-sans">{insight.finding}</p>
        </div>

        <div>
          <strong className="text-blue-400 uppercase tracking-wider text-[10px] block mb-1">Why It Matters To Your Portfolio</strong>
          <p className="text-slate-300 leading-relaxed font-sans">{insight.why_it_matters}</p>
        </div>

        <div>
          <strong className="text-emerald-400 uppercase tracking-wider text-[10px] block mb-1">Suggested Action</strong>
          <p className="bg-emerald-950/20 border border-emerald-800/40 p-3 rounded-xl text-emerald-200 leading-relaxed font-sans flex items-start gap-2">
            <ArrowUpRight className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
            <span>{insight.suggested_action}</span>
          </p>
        </div>
      </div>

      {/* Expandable Audit Trail & Evidence Drawer */}
      <div className="border-t border-slate-800 pt-3">
        <button
          onClick={() => setShowEvidence(!showEvidence)}
          className="flex items-center justify-between w-full text-xs font-semibold text-slate-400 hover:text-blue-400 transition-colors"
        >
          <div className="flex items-center gap-1.5">
            <Database className="w-3.5 h-3.5 text-blue-400" />
            <span>Audit Trail: {insight.evidence.length} Verifiable Evidence Record(s)</span>
          </div>
          {showEvidence ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
        </button>

        {showEvidence && (
          <div className="mt-3 space-y-2">
            {insight.evidence.map((ev, idx) => (
              <div key={idx} className="p-3 rounded-xl bg-slate-950 border border-slate-800 font-mono text-[11px] text-slate-300 space-y-1">
                <div className="flex justify-between text-blue-400 font-bold">
                  <span>ID: {ev.evidence_id}</span>
                  <span>Source: {ev.source}</span>
                </div>
                <div>Reference: {ev.source_reference}</div>
                <div>Field: <span className="text-slate-200">{ev.field}</span> = <strong className="text-white">{String(ev.value)}</strong></div>
                {ev.transformation && <div className="text-slate-400 text-[10px]">Formula: {ev.transformation}</div>}
              </div>
            ))}

            {insight.limitations && insight.limitations.length > 0 && (
              <div className="p-2.5 rounded-lg bg-slate-900 border border-slate-800 text-[11px] text-slate-400 italic">
                <strong>Limitations:</strong> {insight.limitations.join("; ")}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
