import { useQuery } from '@tanstack/react-query';
import { portfolio as portfolioApi } from '@/services/api';

export default function Portfolio() {
  const { data: summary } = useQuery({
    queryKey: ['portfolio-summary'],
    queryFn: () => portfolioApi.getSummary(),
  });

  const { data: allocation } = useQuery({
    queryKey: ['portfolio-allocation'],
    queryFn: () => portfolioApi.getAllocation(),
  });

  const { data: risk } = useQuery({
    queryKey: ['portfolio-risk'],
    queryFn: () => portfolioApi.getRisk(),
  });

  const s = summary?.data;

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Portfolio Analytics</h1>

      <div className="grid grid-cols-4 gap-4">
        <div className="card">
          <div className="text-sm text-market-text-secondary">Total Value</div>
          <div className="text-2xl font-bold">${s?.totalValue?.toLocaleString() || '---'}</div>
        </div>
        <div className="card">
          <div className="text-sm text-market-text-secondary">Daily P&L</div>
          <div className={`text-2xl font-bold ${(s?.dailyPnl || 0) >= 0 ? 'text-market-green' : 'text-market-red'}`}>
            ${s?.dailyPnl?.toFixed(2) || '---'}
          </div>
        </div>
        <div className="card">
          <div className="text-sm text-market-text-secondary">Total Return</div>
          <div className={`text-2xl font-bold ${(s?.totalReturnPct || 0) >= 0 ? 'text-market-green' : 'text-market-red'}`}>
            {s?.totalReturnPct?.toFixed(2)}%
          </div>
        </div>
        <div className="card">
          <div className="text-sm text-market-text-secondary">Positions</div>
          <div className="text-2xl font-bold">{s?.positionsCount || 0}</div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-6">
        <div className="card">
          <div className="card-header">Asset Allocation</div>
          <div className="h-[250px] bg-market-surface rounded flex items-center justify-center text-market-text-secondary">
            Allocation Chart
          </div>
        </div>
        <div className="card">
          <div className="card-header">Risk Metrics</div>
          {risk?.data && (
            <div className="grid grid-cols-2 gap-3 text-sm">
              <div className="flex justify-between"><span className="text-market-text-secondary">VaR (95%)</span><span className="font-mono">{risk.data.var_95}</span></div>
              <div className="flex justify-between"><span className="text-market-text-secondary">Sharpe Ratio</span><span className="font-mono">{risk.data.sharpe_ratio}</span></div>
              <div className="flex justify-between"><span className="text-market-text-secondary">Sortino</span><span className="font-mono">{risk.data.sortino_ratio}</span></div>
              <div className="flex justify-between"><span className="text-market-text-secondary">Max DD</span><span className="font-mono">{risk.data.max_drawdown_pct?.toFixed(2)}%</span></div>
              <div className="flex justify-between"><span className="text-market-text-secondary">Beta</span><span className="font-mono">{risk.data.beta}</span></div>
              <div className="flex justify-between"><span className="text-market-text-secondary">Volatility</span><span className="font-mono">{risk.data.volatility?.toFixed(4)}</span></div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
