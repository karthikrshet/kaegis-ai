'use client';

import { useState } from 'react';
import { Bell, CheckCircle2, ShieldAlert, Sparkles } from 'lucide-react';

export default function NotificationBell() {
  const [isOpen, setIsOpen] = useState(false);
  const [notifications] = useState([
    { id: 'n1', title: 'Adversarial Prompt Blocked', desc: 'AI Threat Firewall intercepted jailbreak attempt.', time: '2m ago', icon: ShieldAlert, color: 'text-rose-400' },
    { id: 'n2', title: 'RAG Ingestion Complete', desc: '45 chunks indexed in pgvector Knowledge Base.', time: '12m ago', icon: CheckCircle2, color: 'text-emerald-400' },
    { id: 'n3', title: 'Agent Evaluation Passed', desc: 'Atlas (Planner Agent) achieved 95.2% accuracy.', time: '1h ago', icon: Sparkles, color: 'text-amber-400' },
  ]);

  return (
    <div className="relative">
      <button 
        onClick={() => setIsOpen(!isOpen)}
        className="p-2 rounded-xl glass-panel text-slate-300 hover:text-white transition-colors relative"
      >
        <Bell className="w-4 h-4" />
        <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-indigo-500 animate-ping"></span>
      </button>

      {isOpen && (
        <div className="absolute right-0 mt-2 w-80 glass-panel rounded-2xl border border-slate-800 p-4 shadow-2xl z-50 space-y-3">
          <div className="flex items-center justify-between border-b border-slate-800 pb-2">
            <span className="text-xs font-bold text-white uppercase tracking-wider">Notifications</span>
            <span className="text-[10px] text-indigo-400 font-semibold cursor-pointer">Mark all as read</span>
          </div>

          <div className="space-y-2 max-h-64 overflow-y-auto">
            {notifications.map((n) => {
              const Icon = n.icon;
              return (
                <div key={n.id} className="p-2.5 rounded-xl bg-slate-900/60 border border-slate-800 flex items-start space-x-3 text-xs">
                  <Icon className={`w-4 h-4 mt-0.5 ${n.color}`} />
                  <div>
                    <span className="font-bold text-slate-200 block">{n.title}</span>
                    <span className="text-[10px] text-slate-400 block leading-tight">{n.desc}</span>
                    <span className="text-[9px] text-slate-500 block mt-1">{n.time}</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
