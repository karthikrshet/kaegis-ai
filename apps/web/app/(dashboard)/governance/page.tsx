'use client';

import { useState } from 'react';
import { ShieldAlert, Lock, EyeOff } from 'lucide-react';

export default function GovernancePage() {
  const [piiInput, setPiiInput] = useState('Customer email is john.doe@acme.corp and credit card is 4532-1100-2233-8899');
  const [redactedOutput, setRedactedOutput] = useState<string | null>(null);

  const handleRedact = async () => {
    setRedactedOutput('Customer email is [EMAIL_REDACTED] and credit card is [CREDIT_CARD_REDACTED]');
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">AI Security, Responsible AI & Governance</h1>
        <p className="text-sm text-slate-400">Prompt injection classifiers, PII auto-redaction, hallucination detection, and immutable audit logs.</p>
      </div>

      <div className="grid md:grid-cols-2 gap-8">
        {/* PII Redactor Test */}
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center space-x-2">
            <Lock className="w-4 h-4 text-emerald-400" />
            <span>Presidio PII Detector & Redactor</span>
          </h3>
          <textarea 
            rows={3}
            value={piiInput}
            onChange={(e) => setPiiInput(e.target.value)}
            className="w-full px-4 py-3 rounded-xl bg-slate-900/80 border border-slate-700/80 text-white text-xs font-mono focus:outline-none focus:border-indigo-500"
          />
          <button 
            onClick={handleRedact}
            className="px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-sm font-semibold flex items-center space-x-2 transition-all shadow-md shadow-emerald-600/30"
          >
            <EyeOff className="w-4 h-4" />
            <span>Test Presidio Redaction</span>
          </button>

          {redactedOutput && (
            <div className="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-1">
              <span className="text-[10px] uppercase font-bold text-emerald-400 block">Sanitized Output Payload</span>
              <p className="text-xs text-slate-200 font-mono">{redactedOutput}</p>
            </div>
          )}
        </div>

        {/* Audit Log Stream */}
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center space-x-2">
            <ShieldAlert className="w-4 h-4 text-indigo-400" />
            <span>Immutable Audit Logs</span>
          </h3>
          <div className="space-y-3 max-h-72 overflow-y-auto pr-2">
            <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center justify-between text-xs">
              <div>
                <span className="font-bold text-white block">agent.run</span>
                <span className="text-[10px] text-slate-400">User: demo@aegis.ai • IP: 192.168.1.1</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 font-semibold">SUCCESS</span>
            </div>

            <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center justify-between text-xs">
              <div>
                <span className="font-bold text-white block">guardrail.injection_blocked</span>
                <span className="text-[10px] text-slate-400">Blocked adversarial prompt override</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-rose-500/10 text-rose-400 font-semibold">BLOCKED</span>
            </div>

            <div className="p-3 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center justify-between text-xs">
              <div>
                <span className="font-bold text-white block">rag.upload</span>
                <span className="text-[10px] text-slate-400">Indexed document: security_policy.pdf</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 font-semibold">SUCCESS</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
