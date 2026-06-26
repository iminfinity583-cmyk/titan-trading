import { create } from 'zustand';

interface TradingState {
  selectedSymbol: string;
  selectedTimeframe: string;
  orderSide: 'BUY' | 'SELL';
  orderType: string;
  quantity: number;
  price: number | null;
  setSelectedSymbol: (symbol: string) => void;
  setSelectedTimeframe: (tf: string) => void;
  setOrderSide: (side: 'BUY' | 'SELL') => void;
  setOrderType: (type: string) => void;
  setQuantity: (qty: number) => void;
  setPrice: (price: number | null) => void;
  resetOrder: () => void;
}

export const useTradingStore = create<TradingState>((set) => ({
  selectedSymbol: 'AAPL',
  selectedTimeframe: '1d',
  orderSide: 'BUY',
  orderType: 'MARKET',
  quantity: 1,
  price: null,
  setSelectedSymbol: (symbol) => set({ selectedSymbol: symbol }),
  setSelectedTimeframe: (tf) => set({ selectedTimeframe: tf }),
  setOrderSide: (side) => set({ orderSide: side }),
  setOrderType: (type) => set({ orderType: type }),
  setQuantity: (qty) => set({ quantity: qty }),
  setPrice: (price) => set({ price }),
  resetOrder: () => set({ orderSide: 'BUY', orderType: 'MARKET', quantity: 1, price: null }),
}));
