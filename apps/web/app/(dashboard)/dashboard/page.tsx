'use client';

import { Activity, Cpu, DollarSign, AlertTriangle, Zap, CheckCircle2, ShieldCheck } from 'lucide-react';

export default function DashboardOverview() {
  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">System Observability & Monitoring</h1>
          <p className="text-sm text-slate-400">Real-time telemetry, token throughput, latency metrics, and hallucination monitoring.</p>
        </div>
        <div className="flex items-center space-x-2 px-3 py-1.5 rounded-lg glass-panel border border-emerald-500/30 text-emerald-400 text-xs font-medium">
          <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
          <span>OpenTelemetry Engine Connected</span>
        </div>
      </div>

      {/* Telemetry Metric Cards */}
      <div className="grid md:grid-cols-4 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Token Throughput</span>
            <div className="p-2 rounded-lg bg-indigo-500/10 text-indigo-400">
              <Zap className="w-4 h-4" />
            </div>
          </div>
          <div className="text-3xl font-extrabold text-white">450.2 <span className="text-sm font-normal text-slate-400">t/s</span></div>
          <span className="text-xs text-emerald-400 font-medium mt-2 inline-block">↑ 12% vs last hour</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Average Latency</span>
            <div className="p-2 rounded-lg bg-purple-500/10 text-purple-400">
              <Activity className="w-4 h-4" />
            </div>
          </div>
          <div className="text-3xl font-extrabold text-white">185.4 <span className="text-sm font-normal text-slate-400">ms</span></div>
          <span className="text-xs text-emerald-400 font-medium mt-2 inline-block">p95: 320ms</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Hallucination Rate</span>
            <div className="p-2 rounded-lg bg-emerald-500/10 text-emerald-400">
              <ShieldCheck className="w-4 h-4" />
            </div>
          </div>
          <div className="text-3xl font-extrabold text-emerald-400">1.2%</div>
          <span className="text-xs text-slate-400 font-medium mt-2 inline-block">Verified via LLM Judge</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <div className="flex items-center justify-between mb-4">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Estimated Cost Today</span>
            <div className="p-2 rounded-lg bg-amber-500/10 text-amber-400">
              <DollarSign className="w-4 h-4" />
            </div>
          </div>
          <div className="text-3xl font-extrabold text-white">$12.45</div>
          <span className="text-xs text-slate-400 font-medium mt-2 inline-block">Budget limit: $50.00</span>
        </div>
      </div>

      {/* Gateway & Active Cluster Status */}
      <div className="grid md:grid-cols-2 gap-8">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <h3 className="text-base font-bold text-white mb-4">Active LLM Gateway Routes</h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between p-3 rounded-xl bg-slate-900/60 border border-slate-800">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 rounded-full bg-emerald-400"></div>
                <div>
                  <h4 className="text-sm font-semibold text-slate-200">OpenAI (gpt-4o)</h4>
                  <span className="text-xs text-slate-400">Primary Router • Fallback Priority 1</span>
                </div>
              </div>
              <span className="text-xs font-medium text-emerald-400">Active</span>
            </div>

            <div className="flex items-center justify-between p-3 rounded-xl bg-slate-900/60 border border-slate-800">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 rounded-full bg-purple-400"></div>
                <div>
                  <h4 className="text-sm font-semibold text-slate-200">Anthropic (claude-3-5-sonnet)</h4>
                  <span className="text-xs text-slate-400">Coding & Research Fallback</span>
                </div>
              </div>
              <span className="text-xs font-medium text-purple-400">Ready</span>
            </div>

            <div className="flex items-center justify-between p-3 rounded-xl bg-slate-900/60 border border-slate-800">
              <div className="flex items-center space-x-3">
                <div className="w-3 h-3 rounded-full bg-blue-400"></div>
                <div>
                  <h4 className="text-sm font-semibold text-slate-200">Ollama (llama3)</h4>
                  <span className="text-xs text-slate-400">Local Self-Hosted Offline Cluster</span>
                </div>
              </div>
              <span className="text-xs font-medium text-blue-400">Self-Hosted</span>
            </div>
          </div>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <h3 className="text-base font-bold text-white mb-4">Vector Database Clusters</h3>
          <div className="space-y-4">
            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center justify-between">
              <div>
                <h4 className="text-sm font-semibold text-white">pgvector (PostgreSQL 16)</h4>
                <p className="text-xs text-slate-400 mt-1">450 Vectors Indexed • HNSW Index Active</p>
              </div>
              <span className="px-2.5 py-1 rounded-md bg-emerald-500/10 text-emerald-400 text-xs font-semibold">Healthy</span>
            </div>

            <div className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 flex items-center justify-between">
              <div>
                <h4 className="text-sm font-semibold text-white">Qdrant Vector Engine</h4>
                <p className="text-xs text-slate-400 mt-1">1,200 Vectors Indexed • Hybrid Dense/Sparse</p>
              </div>
              <span className="px-2.5 py-1 rounded-md bg-emerald-500/10 text-emerald-400 text-xs font-semibold">Healthy</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
