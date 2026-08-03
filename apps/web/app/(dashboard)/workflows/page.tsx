'use client';

import { useState } from 'react';
import { GitBranch, Play, CheckCircle2, Sliders, Zap } from 'lucide-react';

export default function WorkflowsPage() {
  const [logs, setLogs] = useState<string[]>([]);
  const [isRunning, setIsRunning] = useState(false);

  const runWorkflow = async () => {
    setIsRunning(true);
    setLogs([
      "Trigger node activated: Document Upload Event",
      "Node [RAG_Lookup]: Retrieved 3 high-confidence context chunks",
      "Node [LLM_Summarizer]: Executing gpt-4o prompt template",
      "Node [Email_Dispatch]: Summary dispatched to engineering leads",
      "Workflow Execution SUCCESS (Total time: 420 ms)"
    ]);
    setIsRunning(false);
  };

  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Visual Drag-and-Drop Workflow Builder</h1>
          <p className="text-sm text-slate-400">Orchestrate Triggers (Webhooks, Cron, API), LLM Nodes, RAG Lookups, and SQL Actions.</p>
        </div>
        <button 
          onClick={runWorkflow}
          disabled={isRunning}
          className="px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-sm font-semibold flex items-center space-x-2 transition-all shadow-lg shadow-emerald-600/30"
        >
          <Play className="w-4 h-4" />
          <span>Test Execute Graph</span>
        </button>
      </div>

      {/* Visual Workflow Canvas Simulation */}
      <div className="glass-panel p-8 rounded-2xl border border-slate-800 relative min-h-[340px] flex items-center justify-center">
        <div className="flex flex-col md:flex-row items-center gap-6">
          <div className="p-4 rounded-xl bg-indigo-600/20 border border-indigo-500/40 text-center w-48 shadow-lg">
            <span className="text-[10px] font-bold uppercase text-indigo-400 block mb-1">Trigger Node</span>
            <h4 className="text-sm font-bold text-white">Document Upload</h4>
            <span className="text-[10px] text-slate-400">Webhook / S3 Event</span>
          </div>

          <div className="w-8 h-0.5 bg-slate-700 hidden md:block"></div>

          <div className="p-4 rounded-xl bg-purple-600/20 border border-purple-500/40 text-center w-48 shadow-lg">
            <span className="text-[10px] font-bold uppercase text-purple-400 block mb-1">RAG Node</span>
            <h4 className="text-sm font-bold text-white">pgvector Context</h4>
            <span className="text-[10px] text-slate-400">Top-3 Hybrid Search</span>
          </div>

          <div className="w-8 h-0.5 bg-slate-700 hidden md:block"></div>

          <div className="p-4 rounded-xl bg-pink-600/20 border border-pink-500/40 text-center w-48 shadow-lg">
            <span className="text-[10px] font-bold uppercase text-pink-400 block mb-1">LLM Node</span>
            <h4 className="text-sm font-bold text-white">GPT-4o Synthesis</h4>
            <span className="text-[10px] text-slate-400">Prompt v2.1</span>
          </div>

          <div className="w-8 h-0.5 bg-slate-700 hidden md:block"></div>

          <div className="p-4 rounded-xl bg-emerald-600/20 border border-emerald-500/40 text-center w-48 shadow-lg">
            <span className="text-[10px] font-bold uppercase text-emerald-400 block mb-1">Output Node</span>
            <h4 className="text-sm font-bold text-white">Email Dispatch</h4>
            <span className="text-[10px] text-slate-400">SendGrid Webhook</span>
          </div>
        </div>
      </div>

      {logs.length > 0 && (
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-2">
          <h3 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Execution Log Stream</h3>
          <div className="bg-slate-950 p-4 rounded-xl font-mono text-xs text-slate-300 space-y-1">
            {logs.map((log, idx) => (
              <div key={idx} className="flex items-center space-x-2">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                <span>{log}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
