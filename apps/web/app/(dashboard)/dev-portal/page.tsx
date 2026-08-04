'use client';

import { Terminal, FileCode, BookOpen, Download } from 'lucide-react';

export default function DevPortalPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">Developer Portal & SDK Explorer</h1>
        <p className="text-sm text-slate-400">OpenAPI Specifications, GraphQL Schema, SDK downloads (Python, TypeScript, Go), and Aegis CLI documentation.</p>
      </div>

      <div className="grid md:grid-cols-3 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center space-x-3">
            <Terminal className="w-5 h-5 text-indigo-400" />
            <h3 className="font-bold text-white text-base">Aegis CLI Tool</h3>
          </div>
          <p className="text-xs text-slate-400">Command-line developer utility for agent deployment and workflow graph execution.</p>
          <div className="bg-slate-950 p-3 rounded-xl text-xs text-indigo-300 font-mono">
            pip install aegis-cli
          </div>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center space-x-3">
            <FileCode className="w-5 h-5 text-purple-400" />
            <h3 className="font-bold text-white text-base">TypeScript / Node SDK</h3>
          </div>
          <p className="text-xs text-slate-400">Strictly typed NPM package for Node.js, Next.js, and browser applications.</p>
          <div className="bg-slate-950 p-3 rounded-xl text-xs text-purple-300 font-mono">
            npm install @aegis/sdk
          </div>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <div className="flex items-center space-x-3">
            <BookOpen className="w-5 h-5 text-emerald-400" />
            <h3 className="font-bold text-white text-base">OpenAPI 3.0 Specs</h3>
          </div>
          <p className="text-xs text-slate-400">Interactive Swagger UI documentation and Postman Collection generator.</p>
          <a href="http://localhost:8000/docs" target="_blank" rel="noreferrer" className="inline-block text-xs font-bold text-emerald-400 hover:underline">
            Open Interactive Swagger Docs →
          </a>
        </div>
      </div>
    </div>
  );
}
