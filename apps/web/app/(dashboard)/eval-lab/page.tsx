'use client';

export default function EvalLabPage() {
  const models = [
    { name: 'Claude 3.5 Sonnet', accuracy: '95.2%', hallucination: '0.6%', latency: '210 ms', cost: '$0.003' },
    { name: 'GPT-4o', accuracy: '94.5%', hallucination: '0.8%', latency: '180 ms', cost: '$0.005' },
    { name: 'DeepSeek V3', accuracy: '93.8%', hallucination: '0.9%', latency: '140 ms', cost: '$0.0008' },
    { name: 'Gemini 1.5 Pro', accuracy: '92.8%', hallucination: '1.1%', latency: '160 ms', cost: '$0.0025' },
    { name: 'Llama 3 (Offline)', accuracy: '89.4%', hallucination: '2.1%', latency: '95 ms', cost: '$0.000' },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-white">AI Evaluation Lab & Model Benchmarks</h1>
        <p className="text-sm text-slate-400">Side-by-side benchmark comparison comparing Accuracy, Hallucination %, Toxicity, Faithfulness, Latency, and Cost.</p>
      </div>

      <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-4">
        <h3 className="text-base font-bold text-white">Benchmark Matrix Comparison</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs text-slate-300">
            <thead className="bg-slate-900/80 text-slate-400 uppercase font-semibold">
              <tr>
                <th className="p-3">Model</th>
                <th className="p-3">Accuracy</th>
                <th className="p-3">Hallucination Rate</th>
                <th className="p-3">Avg Latency</th>
                <th className="p-3">Cost / 1k Tokens</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800">
              {models.map((m, idx) => (
                <tr key={idx} className="hover:bg-slate-900/40">
                  <td className="p-3 font-bold text-white">{m.name}</td>
                  <td className="p-3 text-emerald-400 font-semibold">{m.accuracy}</td>
                  <td className="p-3 text-purple-400 font-semibold">{m.hallucination}</td>
                  <td className="p-3">{m.latency}</td>
                  <td className="p-3 text-indigo-400 font-bold">{m.cost}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
