'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  ShieldCheck, 
  LayoutDashboard, 
  Bot, 
  Database, 
  GitBranch, 
  ShieldAlert, 
  Award,
  DollarSign,
  ShoppingBag,
  Sparkles,
  Sliders,
  Terminal,
  Play,
  LogOut,
  Cpu,
  FileText,
  Activity,
  Settings,
  BookOpen
} from 'lucide-react';
import NotificationBell from '@/components/NotificationBell';
import CommandPalette from '@/components/CommandPalette';

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const pathname = usePathname();

  const navItems = [
    { name: 'Overview', path: '/dashboard', icon: LayoutDashboard, color: 'text-blue-400' },
    { name: 'AI Studio', path: '/studio', icon: Sliders, color: 'text-purple-400' },
    { name: 'Agents', path: '/agents', icon: Bot, color: 'text-indigo-400' },
    { name: 'Knowledge', path: '/knowledge', icon: BookOpen, color: 'text-cyan-400' },
    { name: 'RAG Search', path: '/rag', icon: Database, color: 'text-sky-400' },
    { name: 'Prompt Studio', path: '/prompt-studio', icon: FileText, color: 'text-amber-400' },
    { name: 'Workflows', path: '/workflows', icon: GitBranch, color: 'text-emerald-400' },
    { name: 'AI Models', path: '/models', icon: Cpu, color: 'text-purple-400' },
    { name: 'Evaluation', path: '/eval-lab', icon: Sparkles, color: 'text-amber-400' },
    { name: 'Security Center', path: '/security-center', icon: ShieldAlert, color: 'text-rose-400' },
    { name: 'Governance', path: '/compliance', icon: Award, color: 'text-emerald-400' },
    { name: 'Marketplace', path: '/marketplace', icon: ShoppingBag, color: 'text-pink-400' },
    { name: 'Billing', path: '/billing', icon: DollarSign, color: 'text-indigo-400' },
    { name: 'Analytics', path: '/analytics', icon: Activity, color: 'text-blue-400' },
    { name: 'Dev Portal', path: '/dev-portal', icon: Terminal, color: 'text-indigo-400' },
  ];

  return (
    <div className="min-h-screen flex bg-[#09090B] text-zinc-100 selection:bg-blue-600 selection:text-white font-sans antialiased">
      <CommandPalette />

      {/* Sidebar Navigation */}
      <aside className="w-64 border-r border-zinc-800/80 bg-[#0C0E14] flex flex-col justify-between p-4 sticky top-0 h-screen overflow-y-auto">
        <div>
          {/* Logo Header */}
          <div className="flex items-center justify-between px-3 py-4 mb-6 border-b border-zinc-800/80">
            <Link href="/" className="flex items-center space-x-3">
              <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-blue-600 to-purple-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                <ShieldCheck className="w-5 h-5 text-white" />
              </div>
              <div>
                <h2 className="text-base font-extrabold text-white leading-tight tracking-tight">Kaegis <span className="gradient-text">Platform</span></h2>
                <span className="text-[10px] uppercase font-semibold tracking-wider text-blue-400">Enterprise AI OS</span>
              </div>
            </Link>
            <NotificationBell />
          </div>

          {/* Navigation Links */}
          <nav className="space-y-1 text-xs">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.path;
              return (
                <Link
                  key={item.path}
                  href={item.path}
                  className={`flex items-center space-x-3 px-3 py-2.5 rounded-xl font-medium transition-all ${
                    isActive
                      ? 'bg-blue-600/20 text-blue-400 border border-blue-500/30 font-semibold shadow-sm'
                      : 'text-zinc-400 hover:text-zinc-200 hover:bg-zinc-900/60'
                  }`}
                >
                  <Icon className={`w-4 h-4 ${item.color}`} />
                  <span>{item.name}</span>
                </Link>
              );
            })}
          </nav>
        </div>

        {/* Tenant Context & Profile */}
        <div className="pt-4 border-t border-zinc-800/80 space-y-2">
          <div className="flex items-center justify-between text-[11px] text-zinc-400 px-2.5 py-1.5 bg-zinc-900/80 rounded-xl border border-zinc-800">
            <span>Search Platform:</span>
            <span className="text-blue-400 font-mono font-bold text-[10px] px-1.5 py-0.5 rounded bg-zinc-800 border border-zinc-700">Cmd+K</span>
          </div>
          <div className="px-3 py-2.5 rounded-xl glass-panel text-xs">
            <span className="text-zinc-400 block text-[10px] uppercase font-semibold tracking-wider mb-0.5">Active Workspace</span>
            <span className="font-bold text-zinc-200 block truncate">Mastercard Enterprise Risk</span>
          </div>
          <Link href="/" className="flex items-center justify-between px-3 py-2 text-xs text-zinc-400 hover:text-rose-400 transition-colors">
            <span>Sign Out</span>
            <LogOut className="w-4 h-4" />
          </Link>
        </div>
      </aside>

      {/* Main Workspace Canvas */}
      <main className="flex-1 p-8 overflow-y-auto">
        {children}
      </main>
    </div>
  );
}
