import { useQuery } from '@tanstack/react-query';
import { watchlistsApi } from '@/services/api';
import { Star, Plus } from 'lucide-react';

export default function Watchlists() {
  const { data: watchlists } = useQuery({
    queryKey: ['watchlists'],
    queryFn: () => watchlistsApi.getAll(),
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Watchlists</h1>
        <button className="btn-primary flex items-center gap-1">
          <Plus size={16} /> New Watchlist
        </button>
      </div>

      <div className="grid grid-cols-3 gap-4">
        {watchlists?.data?.map((wl: any) => (
          <div key={wl.id} className="card">
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <Star size={16} className={wl.isDefault ? 'text-warning-400 fill-warning-400' : 'text-market-text-secondary'} />
                <span className="font-semibold">{wl.name}</span>
              </div>
              <span className="text-xs text-market-text-secondary">{wl.symbols?.length || 0} symbols</span>
            </div>
            <div className="space-y-1">
              {wl.symbols?.slice(0, 5).map((sym: string) => (
                <div key={sym} className="flex justify-between text-sm py-1 border-b border-market-border last:border-0">
                  <span className="font-mono">{sym}</span>
                  <span className="text-market-text-secondary">---</span>
                </div>
              ))}
              {(wl.symbols?.length || 0) === 0 && (
                <div className="text-sm text-market-text-secondary text-center py-4">Empty watchlist</div>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
