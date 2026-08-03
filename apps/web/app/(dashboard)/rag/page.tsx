'use client';

import { useState } from 'react';
import { Database, Upload, Search, FileText, CheckCircle2 } from 'lucide-react';

export default function RAGPage() {
  const [query, setQuery] = useState('What security standards does Aegis AI comply with?');
  const [results, setResults] = useState<any>(null);

  const handleSearch = async () => {
    setResults({
      retrieved_chunks: [
        {
          id: 'chunk_1',
          score: 0.94,
          content: 'Aegis AI Platform enforces enterprise security by design including AES-256 field encryption, Argon2id passwords, and zero-trust multi-tenant row isolation.',
          metadata: { source: 'aegis_security_whitepaper.pdf', page: 3 },
        },
        {
          id: 'chunk_2',
          score: 0.88,
          content: 'All database queries are automatically filtered by organization_id and workspace_id via TenantMiddleware.',
          metadata: { source: 'architecture_specification.md', page: 12 },
        },
      ],
      compressed_context: '[1] Aegis AI Platform enforces enterprise security...\n[2] All database queries are automatically filtered...',
      citations: [
        { citation_id: 1, source: 'aegis_security_whitepaper.pdf', score: 0.94 },
        { citation_id: 2, source: 'architecture_specification.md', score: 0.88 },
      ],
    });
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">Enterprise RAG & Knowledge Base Manager</h1>
        <p className="text-sm text-slate-400">Ingest documents, manage vector indexes (pgvector, Qdrant), and test Hybrid Semantic Search with citations.</p>
      </div>

      <div className="grid md:grid-cols-3 gap-8">
        {/* Upload Document Panel */}
        <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center space-x-2">
            <Upload className="w-4 h-4 text-indigo-400" />
            <span>Ingest Document</span>
          </h3>
          <div className="border-2 border-dashed border-slate-700/80 rounded-xl p-6 text-center hover:border-indigo-500 transition-colors cursor-pointer">
            <FileText className="w-8 h-8 text-slate-500 mx-auto mb-2" />
            <span className="text-xs text-slate-300 font-medium block">Click or Drag PDF, DOCX, CSV, MD files</span>
            <span className="text-[10px] text-slate-500 block mt-1">Automatic OCR & Chunking</span>
          </div>
        </div>

        {/* Hybrid Search Test Sandbox */}
        <div className="md:col-span-2 glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
          <h3 className="text-base font-bold text-white flex items-center space-x-2">
            <Search className="w-4 h-4 text-cyan-400" />
            <span>Hybrid Search Sandbox (Dense + Sparse BM25)</span>
          </h3>
          <div className="flex gap-3">
            <input 
              type="text" 
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              className="flex-1 px-4 py-2.5 rounded-xl bg-slate-900/80 border border-slate-700/80 text-white text-sm focus:outline-none focus:border-indigo-500"
            />
            <button 
              onClick={handleSearch}
              className="px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-semibold transition-all shadow-md shadow-indigo-600/30"
            >
              Test Hybrid Query
            </button>
          </div>

          {results && (
            <div className="mt-4 space-y-3">
              <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Retrieved Chunks & Citations</h4>
              {results.retrieved_chunks.map((c: any, i: number) => (
                <div key={i} className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1">
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-bold text-indigo-400">[{i+1}] {c.metadata.source}</span>
                    <span className="text-emerald-400 font-semibold">Similarity: {(c.score * 100).toFixed(1)}%</span>
                  </div>
                  <p className="text-xs text-slate-300">{c.content}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
