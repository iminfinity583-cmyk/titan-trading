import { useQuery } from '@tanstack/react-query';
import { journalApi } from '@/services/api';
import { BookOpen, Plus } from 'lucide-react';

export default function Journal() {
  const { data: entries } = useQuery({
    queryKey: ['journal'],
    queryFn: () => journalApi.getAll(),
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Trade Journal</h1>
        <button className="btn-primary flex items-center gap-1">
          <Plus size={16} /> New Entry
        </button>
      </div>

      <div className="space-y-2">
        {entries?.data?.map((entry: any) => (
          <div key={entry.id} className="card">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center gap-3">
                <span className="font-mono font-bold">{entry.symbol}</span>
                <span className={`badge ${entry.direction === 'LONG' ? 'badge-green' : 'badge-red'}`}>{entry.direction}</span>
                {entry.strategy && <span className="text-xs text-market-text-secondary">{entry.strategy}</span>}
              </div>
              <div className={`font-mono font-bold ${(entry.pnl || 0) >= 0 ? 'text-market-green' : 'text-market-red'}`}>
                {entry.pnl ? `$${entry.pnl.toFixed(2)}` : 'Open'}
              </div>
            </div>
            <div className="text-sm text-market-text-secondary">
              Entry: ${entry.entryPrice} · Qty: {entry.quantity}
              {entry.exitPrice && ` · Exit: $${entry.exitPrice}`}
            </div>
            {entry.tradeRationale && <div className="text-sm mt-2 text-market-text">"{entry.tradeRationale}"</div>}
          </div>
        )) || (
          <div className="card text-center py-8 text-market-text-secondary">No journal entries yet</div>
        )}
      </div>
    </div>
  );
}
