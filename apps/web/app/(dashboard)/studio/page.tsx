'use client';

import { useState } from 'react';
import { Sliders, Code, Layers, Sparkles, Database, Bot } from 'lucide-react';

export default function AIStudioPage() {
  const [mode, setMode] = useState<'nocode' | 'lowcode' | 'code'>('lowcode');

  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Aegis AI Studio & Visual Builder</h1>
          <p className="text-sm text-slate-400">Visual No-Code / Low-Code / Code Mode builder for Prompts, Agents, Workflows, Datasets, and Connectors.</p>
        </div>
        <div className="flex items-center space-x-2 p-1 rounded-xl glass-panel border border-slate-800">
          <button 
            onClick={() => setMode('nocode')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${mode === 'nocode' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-white'}`}
          >
            No-Code
          </button>
          <button 
            onClick={() => setMode('lowcode')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${mode === 'lowcode' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-white'}`}
          >
            Low-Code
          </button>
          <button 
            onClick={() => setMode('code')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${mode === 'code' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-white'}`}
          >
            Code Mode
          </button>
        </div>
      </div>

      <div className="grid md:grid-cols-3 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4 hover:border-indigo-500/50 transition-all cursor-pointer">
          <div className="w-10 h-10 rounded-xl bg-indigo-600/20 flex items-center justify-center text-indigo-400">
            <Sparkles className="w-5 h-5" />
          </div>
          <h3 className="font-bold text-white text-base">Prompt Studio Builder</h3>
          <p className="text-xs text-slate-400">Build prompt templates, variable injection rules, and A/B test experiments.</p>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4 hover:border-indigo-500/50 transition-all cursor-pointer">
          <div className="w-10 h-10 rounded-xl bg-purple-600/20 flex items-center justify-center text-purple-400">
            <Bot className="w-5 h-5" />
          </div>
          <h3 className="font-bold text-white text-base">Agent Studio Builder</h3>
          <p className="text-xs text-slate-400">Configure system prompts, tool bindings, memory rules, and model fallbacks.</p>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4 hover:border-indigo-500/50 transition-all cursor-pointer">
          <div className="w-10 h-10 rounded-xl bg-emerald-600/20 flex items-center justify-center text-emerald-400">
            <Layers className="w-5 h-5" />
          </div>
          <h3 className="font-bold text-white text-base">RAG Knowledge Studio</h3>
          <p className="text-xs text-slate-400">Build OCR ingestion pipelines, semantic chunkers, and pgvector indexes.</p>
        </div>
      </div>
    </div>
  );
}
