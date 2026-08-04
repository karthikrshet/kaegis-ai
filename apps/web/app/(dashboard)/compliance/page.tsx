'use client';

import { Award } from 'lucide-react';

export default function CompliancePage() {
  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Compliance & Automated Evidence Center</h1>
          <p className="text-sm text-slate-400">Continuous control monitoring for SOC 2 Type II, GDPR, HIPAA, PCI-DSS v4, ISO 27001, and EU AI Act.</p>
        </div>
        <div className="px-4 py-2 rounded-xl glass-panel border border-emerald-500/30 text-emerald-400 font-bold text-sm flex items-center space-x-2">
          <Award className="w-4 h-4" />
          <span>Overall Readiness: 98.4%</span>
        </div>
      </div>

      {/* Compliance Framework Scorecards */}
      <div className="grid md:grid-cols-3 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-bold text-white">SOC 2 Type II</h3>
            <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs font-semibold">100% Compliant</span>
          </div>
          <p className="text-xs text-slate-400">48 / 50 Controls passed. Continuous automated evidence collection active.</p>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-bold text-white">GDPR & Privacy</h3>
            <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs font-semibold">100% Compliant</span>
          </div>
          <p className="text-xs text-slate-400">Presidio PII auto-redaction & data subject request endpoints verified.</p>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-bold text-white">EU AI Act Readiness</h3>
            <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs font-semibold">Ready</span>
          </div>
          <p className="text-xs text-slate-400">18 / 18 High-risk AI controls passed including explainability and human override.</p>
        </div>
      </div>
    </div>
  );
}
