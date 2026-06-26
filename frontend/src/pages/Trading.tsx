import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { market, trading } from '@/services/api';
import { useTradingStore } from '@/store/tradingStore';
import toast from 'react-hot-toast';

export default function Trading() {
  const { selectedSymbol, setSelectedSymbol, orderSide, setOrderSide, orderType, setOrderType, quantity, setQuantity, price, setPrice, resetOrder } = useTradingStore();
  const [showOrderBook, setShowOrderBook] = useState(true);

  const { data: orderBook } = useQuery({
    queryKey: ['orderbook', selectedSymbol],
    queryFn: () => market.getOrderBook(selectedSymbol, 10),
    refetchInterval: 2000,
  });

  const { data: positions } = useQuery({
    queryKey: ['positions'],
    queryFn: () => trading.getPositions(),
  });

  const { data: orders } = useQuery({
    queryKey: ['orders'],
    queryFn: () => trading.getOrders(),
  });

  const placeOrder = async () => {
    try {
      await trading.placeOrder({
        symbol: selectedSymbol,
        side: orderSide,
        order_type: orderType,
        quantity,
        price: orderType === 'LIMIT' ? price : undefined,
      });
      toast.success(`${orderSide} order placed for ${quantity} ${selectedSymbol}`);
      resetOrder();
    } catch {
      toast.error('Order failed');
    }
  };

  const bids = orderBook?.data?.bids?.slice(0, 5) || [];
  const asks = orderBook?.data?.asks?.slice(0, 5) || [];

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Trading Terminal</h1>

      <div className="grid grid-cols-4 gap-6">
        <div className="col-span-3 space-y-4">
          <div className="card">
            <div className="flex items-center gap-2 mb-4">
              <input className="input w-32 font-mono text-lg" value={selectedSymbol} onChange={(e) => setSelectedSymbol(e.target.value.toUpperCase())} />
              <div className="flex gap-1">
                {['1m','5m','15m','1h','4h','1d','1w'].map((tf) => (
                  <button key={tf} className="btn-ghost text-xs px-2 py-1">{tf}</button>
                ))}
              </div>
            </div>
            <div className="h-[400px] bg-market-surface rounded flex items-center justify-center text-market-text-secondary">
              Chart Component - {selectedSymbol}
            </div>
          </div>

          <div className="card">
            <div className="card-header">Open Positions</div>
            <table className="w-full text-sm">
              <thead>
                <tr className="text-market-text-secondary border-b border-market-border">
                  <th className="text-left py-2">Symbol</th>
                  <th className="text-left">Direction</th>
                  <th className="text-right">Qty</th>
                  <th className="text-right">Entry</th>
                  <th className="text-right">Current</th>
                  <th className="text-right">P&L</th>
                </tr>
              </thead>
              <tbody>
                {positions?.data?.map((p: any) => (
                  <tr key={p.id} className="border-b border-market-border">
                    <td className="py-2 font-medium">{p.symbol}</td>
                    <td><span className={p.direction === 'LONG' ? 'badge-green' : 'badge-red'}>{p.direction}</span></td>
                    <td className="text-right">{p.quantity}</td>
                    <td className="text-right">${p.avgEntryPrice}</td>
                    <td className="text-right">${p.currentPrice}</td>
                    <td className={`text-right ${p.unrealizedPnl >= 0 ? 'text-market-green' : 'text-market-red'}`}>
                      ${p.unrealizedPnl.toFixed(2)}
                    </td>
                  </tr>
                )) || (
                  <tr><td colSpan={6} className="text-center py-4 text-market-text-secondary">No open positions</td></tr>
                )}
              </tbody>
            </table>
          </div>
        </div>

        <div className="space-y-4">
          <div className="card">
            <div className="card-header">Place Order</div>
            <div className="flex gap-2 mb-4">
              <button className={`flex-1 py-2 rounded font-medium text-sm ${orderSide === 'BUY' ? 'bg-market-green text-white' : 'bg-market-surface text-market-text-secondary'}`} onClick={() => setOrderSide('BUY')}>Buy</button>
              <button className={`flex-1 py-2 rounded font-medium text-sm ${orderSide === 'SELL' ? 'bg-market-red text-white' : 'bg-market-surface text-market-text-secondary'}`} onClick={() => setOrderSide('SELL')}>Sell</button>
            </div>
            <div className="space-y-3">
              <div>
                <label className="text-xs text-market-text-secondary">Order Type</label>
                <select className="input" value={orderType} onChange={(e) => setOrderType(e.target.value)}>
                  <option value="MARKET">Market</option>
                  <option value="LIMIT">Limit</option>
                  <option value="STOP">Stop</option>
                </select>
              </div>
              <div>
                <label className="text-xs text-market-text-secondary">Quantity</label>
                <input className="input" type="number" value={quantity} onChange={(e) => setQuantity(Number(e.target.value))} min={0} step={1} />
              </div>
              {orderType !== 'MARKET' && (
                <div>
                  <label className="text-xs text-market-text-secondary">Price</label>
                  <input className="input" type="number" value={price || ''} onChange={(e) => setPrice(Number(e.target.value))} step={0.01} />
                </div>
              )}
              <button onClick={placeOrder} className={`w-full py-3 rounded font-semibold text-sm text-white ${orderSide === 'BUY' ? 'bg-market-green hover:bg-market-green/90' : 'bg-market-red hover:bg-market-red/90'}`}>
                {orderSide} {quantity} {selectedSymbol}
              </button>
            </div>
          </div>

          {showOrderBook && (
            <div className="card">
              <div className="card-header">Order Book</div>
              <div className="space-y-1 text-xs font-mono">
                {asks.reverse().map((a: any, i: number) => (
                  <div key={i} className="flex justify-between text-market-red">
                    <span>{a.size}</span>
                    <span>{a.orders}</span>
                    <span>${a.price.toFixed(2)}</span>
                  </div>
                ))}
                <div className="border-t border-b border-market-border py-1 my-1 text-center text-sm font-bold">
                  ${bids[0]?.price && asks[0]?.price ? ((bids[0].price + asks[0].price) / 2).toFixed(2) : '---'}
                </div>
                {bids.map((b: any, i: number) => (
                  <div key={i} className="flex justify-between text-market-green">
                    <span>${b.price.toFixed(2)}</span>
                    <span>{b.orders}</span>
                    <span>{b.size}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
