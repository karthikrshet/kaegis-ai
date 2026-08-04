'use client';

export default function SecurityCenterPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">AI Threat Firewall & Security Operations (SOC)</h1>
        <p className="text-sm text-slate-400">Real-time prompt firewall, secrets leakage prevention (OpenAI/AWS keys), malware URL reputation, and user risk scores.</p>
      </div>

      <div className="grid md:grid-cols-4 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Org Security Score</span>
          <div className="text-3xl font-extrabold text-emerald-400">96.5 / 100</div>
          <span className="text-xs text-slate-400 mt-2 block">Enterprise Grade</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Prompt Attacks Blocked (24h)</span>
          <div className="text-3xl font-extrabold text-white">42</div>
          <span className="text-xs text-rose-400 font-medium mt-2 block">100% Intercepted</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Secrets Leaks Prevented</span>
          <div className="text-3xl font-extrabold text-indigo-400">5</div>
          <span className="text-xs text-slate-400 mt-2 block">OpenAI / AWS API Keys</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Active Threats</span>
          <div className="text-3xl font-extrabold text-emerald-400">0</div>
          <span className="text-xs text-emerald-400 font-medium mt-2 block">All Systems Secure</span>
        </div>
      </div>
    </div>
  );
}
