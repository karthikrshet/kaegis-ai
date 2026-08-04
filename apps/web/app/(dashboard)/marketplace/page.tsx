'use client';

import { Star } from 'lucide-react';

export default function MarketplacePage() {
  const items = [
    { title: 'Enterprise SQL Data Analyst Agent', type: 'Agent', author: 'Aegis AI Team', downloads: 1250, rating: 4.9 },
    { title: 'Automated Security Audit & Compliance Workflow', type: 'Workflow', author: 'Mastercard Security Community', downloads: 890, rating: 5.0 },
    { title: 'Chroma & Milvus Hybrid Search Connector', type: 'Plugin', author: 'Open Source Community', downloads: 430, rating: 4.7 },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">Agent, Workflow & Plugin Marketplace</h1>
        <p className="text-sm text-slate-400">Install community agents, enterprise workflow templates, and custom vector store connectors.</p>
      </div>

      <div className="grid md:grid-cols-3 gap-6">
        {items.map((item, idx) => (
          <div key={idx} className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4 hover:border-indigo-500/50 transition-all">
            <div className="flex items-center justify-between">
              <span className="px-2.5 py-1 rounded-md bg-indigo-600/20 text-indigo-400 text-xs font-semibold">{item.type}</span>
              <div className="flex items-center space-x-1 text-amber-400 text-xs font-bold">
                <Star className="w-3.5 h-3.5 fill-amber-400" />
                <span>{item.rating}</span>
              </div>
            </div>
            <h3 className="font-bold text-white text-base">{item.title}</h3>
            <span className="text-xs text-slate-400 block">By {item.author}</span>
            <div className="flex items-center justify-between pt-4 border-t border-slate-800">
              <span className="text-xs text-slate-500">{item.downloads} Installs</span>
              <button className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold transition-all">
                Install Template
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
