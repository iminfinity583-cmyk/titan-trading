import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { analysis, market } from '@/services/api';

type Tab = 'smc' | 'volume-profile' | 'order-flow' | 'indicators' | 'scanner';

export default function Analytics() {
  const [activeTab, setActiveTab] = useState<Tab>('smc');
  const [symbol, setSymbol] = useState('AAPL');
  const [timeframe, setTimeframe] = useState('1h');

  const { data: smcData } = useQuery({
    queryKey: ['smc', symbol, timeframe],
    queryFn: () => analysis.getSMC(symbol, timeframe),
    enabled: activeTab === 'smc',
  });

  const { data: vpData } = useQuery({
    queryKey: ['volume-profile', symbol],
    queryFn: () => analysis.getVolumeProfile(symbol, '1d'),
    enabled: activeTab === 'volume-profile',
  });

  const { data: ofData } = useQuery({
    queryKey: ['order-flow', symbol],
    queryFn: () => analysis.getOrderFlow(symbol, '1d'),
    enabled: activeTab === 'order-flow',
  });

  const tabs: { id: Tab; label: string }[] = [
    { id: 'smc', label: 'SMC / ICT' },
    { id: 'volume-profile', label: 'Volume Profile' },
    { id: 'order-flow', label: 'Order Flow' },
    { id: 'indicators', label: 'Indicators' },
    { id: 'scanner', label: 'Scanner' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Market Analytics</h1>
        <div className="flex gap-2">
          <input className="input w-32 font-mono" value={symbol} onChange={(e) => setSymbol(e.target.value.toUpperCase())} />
          <select className="input w-24" value={timeframe} onChange={(e) => setTimeframe(e.target.value)}>
            {['1m','5m','15m','1h','4h','1d','1w'].map(t => <option key={t} value={t}>{t}</option>)}
          </select>
        </div>
      </div>

      <div className="flex gap-1 bg-market-surface rounded-lg p-1">
        {tabs.map(tab => (
          <button key={tab.id} className={`px-4 py-2 rounded-md text-sm font-medium transition-all ${activeTab === tab.id ? 'bg-primary-600 text-white' : 'text-market-text-secondary hover:text-market-text'}`} onClick={() => setActiveTab(tab.id)}>
            {tab.label}
          </button>
        ))}
      </div>

      <div className="card">
        {activeTab === 'smc' && (
          <div className="space-y-4">
            <div className="card-header">Smart Money Concepts & ICT Analysis</div>
            <div className="grid grid-cols-2 gap-6">
              <div>
                <h3 className="text-sm font-semibold mb-2">Market Structure</h3>
                <pre className="text-xs font-mono bg-market-surface p-3 rounded">{JSON.stringify(smcData?.data?.marketStructure, null, 2)}</pre>
                <h3 className="text-sm font-semibold mt-4 mb-2">Order Blocks ({smcData?.data?.orderBlocks?.length || 0})</h3>
                <div className="space-y-1 text-xs">
                  {smcData?.data?.orderBlocks?.slice(0, 10).map((ob: any, i: number) => (
                    <div key={i} className="flex justify-between bg-market-surface p-2 rounded">
                      <span className={ob.type === 'bullish' ? 'text-market-green' : 'text-market-red'}>{ob.type.toUpperCase()}</span>
                      <span>{ob.high.toFixed(2)} / {ob.low.toFixed(2)}</span>
                      <span className="text-market-text-secondary">{ob.strength}</span>
                    </div>
                  ))}
                </div>
              </div>
              <div>
                <h3 className="text-sm font-semibold mb-2">Fair Value Gaps ({smcData?.data?.fairValueGaps?.length || 0})</h3>
                <div className="space-y-1 text-xs mb-4">
                  {smcData?.data?.fairValueGaps?.slice(0, 10).map((fvg: any, i: number) => (
                    <div key={i} className="flex justify-between bg-market-surface p-2 rounded">
                      <span className={fvg.type === 'bullish' ? 'text-market-green' : 'text-market-red'}>{fvg.type.toUpperCase()}</span>
                      <span>{fvg.gap_high.toFixed(2)} - {fvg.gap_low.toFixed(2)}</span>
                      <span className="text-market-text-secondary">Size: {fvg.gap_size.toFixed(2)}</span>
                    </div>
                  ))}
                </div>
                <h3 className="text-sm font-semibold mb-2">Liquidity Zones</h3>
                <div className="space-y-1 text-xs">
                  {smcData?.data?.liquidityZones?.slice(0, 5).map((lz: any, i: number) => (
                    <div key={i} className="flex justify-between bg-market-surface p-2 rounded">
                      <span className="text-warning-400">{lz.type}</span>
                      <span>${lz.price.toFixed(2)}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'volume-profile' && (
          <div>
            <div className="card-header">Volume Profile</div>
            <div className="grid grid-cols-3 gap-4 mb-6">
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Point of Control</div>
                <div className="text-lg font-bold">${vpData?.data?.poc_price?.toFixed(2) || '---'}</div>
              </div>
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Value Area High</div>
                <div className="text-lg font-bold text-market-green">${vpData?.data?.value_area_high?.toFixed(2) || '---'}</div>
              </div>
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Value Area Low</div>
                <div className="text-lg font-bold text-market-red">${vpData?.data?.value_area_low?.toFixed(2) || '---'}</div>
              </div>
            </div>
            <div className="h-[300px] bg-market-surface rounded flex items-center justify-center text-market-text-secondary">
              Volume Profile Histogram
            </div>
          </div>
        )}

        {activeTab === 'order-flow' && (
          <div>
            <div className="card-header">Order Flow Analysis</div>
            <div className="grid grid-cols-4 gap-4 mb-6">
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Bid Volume</div>
                <div className="font-bold text-market-green">{ofData?.data?.bids_volume?.toLocaleString() || '---'}</div>
              </div>
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Ask Volume</div>
                <div className="font-bold text-market-red">{ofData?.data?.asks_volume?.toLocaleString() || '---'}</div>
              </div>
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Delta</div>
                <div className={`font-bold ${(ofData?.data?.delta || 0) >= 0 ? 'text-market-green' : 'text-market-red'}`}>
                  {ofData?.data?.delta?.toLocaleString() || '---'}
                </div>
              </div>
              <div className="bg-market-surface p-3 rounded">
                <div className="text-xs text-market-text-secondary">Cumulative Delta</div>
                <div className={`font-bold ${(ofData?.data?.cumulative_delta || 0) >= 0 ? 'text-market-green' : 'text-market-red'}`}>
                  {ofData?.data?.cumulative_delta?.toLocaleString() || '---'}
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'indicators' && (
          <div>
            <div className="card-header">Technical Indicators</div>
            <p className="text-market-text-secondary">Select indicators to compute: SMA, EMA, RSI, MACD, Bollinger Bands, ATR, Stochastic</p>
          </div>
        )}

        {activeTab === 'scanner' && (
          <div>
            <div className="card-header">Market Scanner</div>
            <div className="flex gap-2 mb-4">
              {['gainers', 'losers', 'most_active', 'new_high', 'new_low'].map(type => (
                <button key={type} className="btn-ghost text-sm capitalize">{type.replace('_', ' ')}</button>
              ))}
            </div>
            <p className="text-market-text-secondary py-8 text-center">Scanner results will appear here</p>
          </div>
        )}
      </div>
    </div>
  );
}
