import { useQuery } from '@tanstack/react-query';
import { market, portfolio, ai, newsApi } from '@/services/api';
import { TrendingUp, TrendingDown, DollarSign, Activity, BarChart3, Newspaper } from 'lucide-react';
import { useTradingStore } from '@/store/tradingStore';

function StatCard({ icon: Icon, label, value, change, changeLabel }: any) {
  return (
    <div className="card">
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm text-market-text-secondary">{label}</span>
        <Icon size={18} className="text-primary-400" />
      </div>
      <div className="text-2xl font-bold">{value}</div>
      {change !== undefined && (
        <div className={`text-sm flex items-center mt-1 ${change >= 0 ? 'text-market-green' : 'text-market-red'}`}>
          {change >= 0 ? <TrendingUp size={14} className="mr-1" /> : <TrendingDown size={14} className="mr-1" />}
          {change > 0 ? '+' : ''}{change}% {changeLabel}
        </div>
      )}
    </div>
  );
}

export default function Dashboard() {
  const { selectedSymbol } = useTradingStore();

  const { data: quote } = useQuery({
    queryKey: ['quote', selectedSymbol],
    queryFn: () => market.getQuote(selectedSymbol),
    refetchInterval: 5000,
  });

  const { data: signals } = useQuery({
    queryKey: ['ai-signals'],
    queryFn: () => ai.getSignals('SPY'),
  });

  const { data: newsData } = useQuery({
    queryKey: ['news'],
    queryFn: () => newsApi.getHeadlines('SPY,AAPL,MSFT'),
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Dashboard</h1>
        <div className="flex gap-2">
          <input className="input w-48" placeholder="Search instruments..." />
        </div>
      </div>

      <div className="grid grid-cols-4 gap-4">
        <StatCard icon={DollarSign} label="Portfolio Value" value="$124,582" change={2.4} changeLabel="today" />
        <StatCard icon={Activity} label="Daily P&L" value="+$2,847" change={1.8} changeLabel={undefined} />
        <StatCard icon={TrendingUp} label="Open Positions" value="7" />
        <StatCard icon={BarChart3} label="Buying Power" value="$48,250" />
      </div>

      <div className="grid grid-cols-3 gap-6">
        <div className="col-span-2">
          <div className="card">
            <div className="card-header">Market Overview</div>
            <div className="text-center py-12 text-market-text-secondary">
              {quote?.data ? (
                <div>
                  <div className="text-4xl font-bold mb-2">${quote.data.last}</div>
                  <div className={`text-lg ${quote.data.change >= 0 ? 'text-market-green' : 'text-market-red'}`}>
                    {quote.data.change >= 0 ? '+' : ''}{quote.data.change} ({quote.data.changePct}%)
                  </div>
                </div>
              ) : (
                <div>Select a symbol to view market data</div>
              )}
            </div>
          </div>
        </div>

        <div className="space-y-4">
          <div className="card">
            <div className="card-header">AI Signals</div>
            {signals?.data?.slice(0, 3).map((s: any) => (
              <div key={s.id} className="flex items-center justify-between py-2 border-b border-market-border last:border-0">
                <div>
                  <span className="font-medium">{s.symbol}</span>
                  <span className={`ml-2 badge ${s.signalType === 'LONG' ? 'badge-green' : s.signalType === 'SHORT' ? 'badge-red' : 'badge-neutral'}`}>
                    {s.signalType}
                  </span>
                </div>
                <span className="text-sm">{s.confidenceScore}%</span>
              </div>
            ))}
          </div>

          <div className="card">
            <div className="card-header">Latest News</div>
            {newsData?.data?.slice(0, 4).map((n: any) => (
              <div key={n.id} className="py-2 border-b border-market-border last:border-0">
                <div className="text-sm line-clamp-2">{n.headline}</div>
                <div className="text-xs text-market-text-secondary mt-1">{n.source} · {new Date(n.publishedAt).toLocaleString()}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
