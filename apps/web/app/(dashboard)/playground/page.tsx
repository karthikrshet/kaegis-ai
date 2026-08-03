'use client';

import { useState } from 'react';
import { Play, Sparkles, Sliders } from 'lucide-react';

export default function AIPlaygroundPage() {
  const [prompt, setPrompt] = useState('Compare the security architecture of Aegis AI Platform vs standard enterprise AI clouds.');
  const [modelA, setModelA] = useState('gpt-4o');
  const [modelB, setModelB] = useState('claude-3-5-sonnet');
  const [isComparing, setIsComparing] = useState(false);
  const [results, setResults] = useState<any>(null);

  const handleRunComparison = async () => {
    setIsComparing(true);
    setResults({
      model_a: { model: modelA, response: `[OpenAI ${modelA}]: Aegis AI Platform enforces zero-trust multi-tenancy with AES-256 field encryption and presidio PII masking.`, latency_ms: 180, cost: '$0.005' },
      model_b: { model: modelB, response: `[Anthropic ${modelB}]: Aegis AI provides complete open-source LLMOps, MLOps, and SOC threat firewall protection.`, latency_ms: 210, cost: '$0.003' },
    });
    setIsComparing(false);
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">Enterprise Multi-Model AI Playground</h1>
        <p className="text-sm text-slate-400">Side-by-side prompt testing and live response streaming across OpenAI, Claude, Gemini, DeepSeek, and Llama 3.</p>
      </div>

      <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
        <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider">Test Prompt Template</label>
        <textarea 
          rows={3}
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          className="w-full px-4 py-3 rounded-xl bg-slate-900/80 border border-slate-700/80 text-white text-sm focus:outline-none focus:border-indigo-500"
        />
        <div className="flex items-center justify-between">
          <div className="flex space-x-4">
            <select value={modelA} onChange={(e) => setModelA(e.target.value)} className="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-white">
              <option value="gpt-4o">OpenAI (gpt-4o)</option>
              <option value="deepseek-v3">DeepSeek (deepseek-v3)</option>
            </select>
            <select value={modelB} onChange={(e) => setModelB(e.target.value)} className="px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-white">
              <option value="claude-3-5-sonnet">Anthropic (claude-3-5-sonnet)</option>
              <option value="gemini-1.5-pro">Google Gemini (gemini-1.5-pro)</option>
            </select>
          </div>
          <button 
            onClick={handleRunComparison}
            disabled={isComparing}
            className="px-6 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold flex items-center space-x-2 transition-all shadow-md shadow-indigo-600/30"
          >
            <Play className="w-4 h-4" />
            <span>Run Side-by-Side Comparison</span>
          </button>
        </div>
      </div>

      {results && (
        <div className="grid md:grid-cols-2 gap-6">
          <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-3">
            <div className="flex items-center justify-between border-b border-slate-800 pb-2">
              <span className="font-bold text-indigo-400 text-sm">{results.model_a.model}</span>
              <span className="text-xs text-slate-400">{results.model_a.latency_ms} ms • {results.model_a.cost}</span>
            </div>
            <p className="text-xs text-slate-300 bg-slate-950 p-4 rounded-xl font-mono">{results.model_a.response}</p>
          </div>

          <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-3">
            <div className="flex items-center justify-between border-b border-slate-800 pb-2">
              <span className="font-bold text-purple-400 text-sm">{results.model_b.model}</span>
              <span className="text-xs text-slate-400">{results.model_b.latency_ms} ms • {results.model_b.cost}</span>
            </div>
            <p className="text-xs text-slate-300 bg-slate-950 p-4 rounded-xl font-mono">{results.model_b.response}</p>
          </div>
        </div>
      )}
    </div>
  );
}
