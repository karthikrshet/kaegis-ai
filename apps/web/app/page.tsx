'use client';

import Link from 'next/link';
import { 
  ShieldCheck, 
  Cpu, 
  Layers, 
  GitBranch, 
  Activity, 
  Lock, 
  Terminal, 
  ArrowRight,
  Database,
  User,
  Sparkles,
  Server,
  Zap,
  Bot
} from 'lucide-react';

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-[#09090B] text-zinc-100 selection:bg-blue-600 selection:text-white font-sans antialiased">
      {/* Header Navigation */}
      <header className="sticky top-0 z-50 glass-panel border-b border-zinc-800/80 bg-[#09090B]/80 backdrop-blur-md">
        <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-blue-600 to-purple-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
              <ShieldCheck className="w-6 h-6 text-white" />
            </div>
            <span className="text-xl font-bold tracking-tight text-white">Kaegis <span className="gradient-text">Platform</span></span>
          </div>

          <nav className="hidden lg:flex items-center space-x-8 text-xs font-semibold text-zinc-300">
            <a href="#features" className="hover:text-white transition-colors">Platform</a>
            <a href="#architecture" className="hover:text-white transition-colors">Architecture</a>
            <a href="#security" className="hover:text-white transition-colors">Security & SOC</a>
            <Link href="/dev-portal" className="hover:text-white transition-colors">Docs & SDKs</Link>
            <Link href="/marketplace" className="hover:text-white transition-colors">Marketplace</Link>
            <a href="#pricing" className="hover:text-white transition-colors">Pricing</a>
            <a href="https://github.com/karthikrshet/kaegis-ai" target="_blank" rel="noreferrer" className="hover:text-white transition-colors">GitHub</a>
          </nav>

          <div className="flex items-center space-x-4">
            <Link 
              href="/dashboard" 
              className="px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-semibold transition-all shadow-lg shadow-blue-600/30 flex items-center space-x-2"
            >
              <span>Launch Enterprise Console</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative pt-24 pb-20 overflow-hidden">
        <div className="max-w-7xl mx-auto px-6 text-center">
          <div className="inline-flex items-center space-x-2 px-4 py-1.5 rounded-full glass-panel border border-blue-500/30 text-blue-400 text-xs font-semibold uppercase tracking-wider mb-8">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>Kaegis AI • The Open Enterprise AI Operating System</span>
          </div>

          <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight max-w-5xl mx-auto leading-tight mb-8">
            Build, Deploy, Govern & Scale <br />
            <span className="gradient-text">Enterprise AI Applications</span>
          </h1>

          <p className="text-lg md:text-xl text-zinc-400 max-w-3xl mx-auto mb-12 leading-relaxed">
            One platform integrating <strong>Agentic AI</strong>, <strong>Hybrid RAG</strong>, <strong>Visual Workflows</strong>, 
            <strong>LLMOps</strong>, <strong>MLflow</strong>, and <strong>SOC AI Threat Firewalls</strong> into a unified enterprise operating system.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-20">
            <Link 
              href="/dashboard"
              className="w-full sm:w-auto px-8 py-4 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-semibold shadow-xl shadow-blue-600/30 transition-all flex items-center justify-center space-x-3 text-sm"
            >
              <Terminal className="w-5 h-5" />
              <span>Get Started Free</span>
            </Link>
            <a 
              href="https://github.com/karthikrshet/kaegis-ai" 
              target="_blank" 
              rel="noreferrer"
              className="w-full sm:w-auto px-8 py-4 rounded-xl glass-panel hover:bg-zinc-800/60 text-zinc-200 font-semibold border border-zinc-700/80 transition-all flex items-center justify-center space-x-2 text-sm"
            >
              <span>View Source on GitHub</span>
            </a>
          </div>

          {/* Animated Architecture Pipeline Visual */}
          <div id="architecture" className="glass-panel p-8 rounded-3xl border border-zinc-800 space-y-6 max-w-6xl mx-auto text-left shadow-2xl relative overflow-hidden">
            <div className="flex items-center justify-between border-b border-zinc-800/80 pb-4">
              <span className="text-xs font-bold uppercase tracking-wider text-blue-400 flex items-center space-x-2">
                <Sparkles className="w-4 h-4 animate-spin text-blue-400" />
                <span>Realtime Architecture Execution Pipeline</span>
              </span>
              <span className="text-[11px] text-zinc-500 font-mono">Kaegis Kernel v1.0</span>
            </div>

            <div className="grid grid-cols-2 md:grid-cols-7 gap-3 text-center">
              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <User className="w-5 h-5 text-blue-400 mx-auto" />
                <span className="text-xs font-bold text-white block">1. User Request</span>
                <span className="text-[10px] text-zinc-500 block">REST / WebSockets</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <ShieldCheck className="w-5 h-5 text-purple-400 mx-auto" />
                <span className="text-xs font-bold text-white block">2. API Gateway</span>
                <span className="text-[10px] text-zinc-500 block">RBAC & Firewall</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <Cpu className="w-5 h-5 text-indigo-400 mx-auto" />
                <span className="text-xs font-bold text-white block">3. LLM Gateway</span>
                <span className="text-[10px] text-zinc-500 block">OpenAI / Claude / Llama</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <Bot className="w-5 h-5 text-pink-400 mx-auto" />
                <span className="text-xs font-bold text-white block">4. Multi-Agent</span>
                <span className="text-[10px] text-zinc-500 block">Planner & Supervisor</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <GitBranch className="w-5 h-5 text-emerald-400 mx-auto" />
                <span className="text-xs font-bold text-white block">5. Workflow</span>
                <span className="text-[10px] text-zinc-500 block">BPMN Graph Engine</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <Database className="w-5 h-5 text-cyan-400 mx-auto" />
                <span className="text-xs font-bold text-white block">6. Knowledge</span>
                <span className="text-[10px] text-zinc-500 block">pgvector RAG Search</span>
              </div>

              <div className="p-3.5 rounded-2xl bg-zinc-900/80 border border-zinc-800 space-y-2">
                <Activity className="w-5 h-5 text-amber-400 mx-auto" />
                <span className="text-xs font-bold text-white block">7. Telemetry</span>
                <span className="text-[10px] text-zinc-500 block">Audit & OpenTelemetry</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-zinc-800/80 py-12 bg-[#0C0E14]">
        <div className="max-w-7xl mx-auto px-6 text-center text-zinc-500 text-xs space-y-2">
          <p>© 2026 Kaegis AI Inc. Released under Apache-2.0 Open Source License.</p>
          <p className="text-zinc-600">github.com/karthikrshet/kaegis-ai</p>
        </div>
      </footer>
    </div>
  );
}
