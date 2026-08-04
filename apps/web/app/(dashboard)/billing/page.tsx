'use client';

export default function BillingPage() {
  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Enterprise Billing & Cost Allocation</h1>
          <p className="text-sm text-slate-400">Stripe metered billing, AI token usage, seat licenses, GST/VAT tax compliance, and budget caps.</p>
        </div>
      </div>

      <div className="grid md:grid-cols-3 gap-6">
        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Current Month Spend</span>
          <div className="text-3xl font-extrabold text-white">$1,245.00</div>
          <span className="text-xs text-slate-400 mt-2 block">Monthly Budget Cap: $5,000.00</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">Active Seat Licenses</span>
          <div className="text-3xl font-extrabold text-white">10 Seats</div>
          <span className="text-xs text-indigo-400 font-medium mt-2 block">$25 / seat / month</span>
        </div>

        <div className="glass-panel p-6 rounded-2xl border border-slate-800">
          <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block mb-2">AI Tokens Consumed</span>
          <div className="text-3xl font-extrabold text-indigo-400">17,000,000</div>
          <span className="text-xs text-emerald-400 font-medium mt-2 block">Metered via Stripe Usage API</span>
        </div>
      </div>
    </div>
  );
}
