'use client';

import { useState, useEffect } from 'react';
import { Search, Bot, Database, GitBranch, ShieldAlert, Sparkles } from 'lucide-react';
import { useRouter } from 'next/navigation';

export default function CommandPalette() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const router = useRouter();

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        setIsOpen((prev) => !prev);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const items = [
    { title: 'Overview & Observability', path: '/dashboard', icon: Search },
    { title: 'AI Agents Orchestrator', path: '/agents', icon: Bot },
    { title: 'RAG Knowledge Manager', path: '/rag', icon: Database },
    { title: 'Visual Workflows Builder', path: '/workflows', icon: GitBranch },
    { title: 'AI Threat Firewall & SOC', path: '/security-center', icon: ShieldAlert },
    { title: 'AI Evaluation Lab', path: '/eval-lab', icon: Sparkles },
  ];

  const filtered = items.filter((item) => item.title.toLowerCase().includes(query.toLowerCase()));

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/70 backdrop-blur-sm z-50 flex items-start justify-center pt-28 px-4">
      <div className="w-full max-w-xl glass-panel rounded-2xl border border-slate-800 shadow-2xl overflow-hidden space-y-4 p-4">
        <div className="flex items-center space-x-3 border-b border-slate-800 pb-3 px-2">
          <Search className="w-5 h-5 text-indigo-400" />
          <input 
            type="text" 
            autoFocus
            placeholder="Type a command or search entities (e.g. Agents, RAG, Workflows)..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="flex-1 bg-transparent text-white text-sm focus:outline-none"
          />
          <span className="text-[10px] text-slate-500 font-mono px-2 py-1 rounded bg-slate-900 border border-slate-800">ESC</span>
        </div>

        <div className="space-y-1 max-h-72 overflow-y-auto">
          {filtered.map((item, idx) => {
            const Icon = item.icon;
            return (
              <div 
                key={idx}
                onClick={() => {
                  router.push(item.path);
                  setIsOpen(false);
                }}
                className="flex items-center space-x-3 px-3 py-2.5 rounded-xl hover:bg-indigo-600/20 text-slate-300 hover:text-white text-xs font-medium cursor-pointer transition-all"
              >
                <Icon className="w-4 h-4 text-indigo-400" />
                <span>{item.title}</span>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
