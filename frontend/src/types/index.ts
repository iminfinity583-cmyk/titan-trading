export interface User {
  id: string;
  username: string;
  email: string;
  fullName?: string;
  roles: string[];
  isActive: boolean;
}

export interface OHLCV {
  timestamp: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
}

export interface Quote {
  symbol: string;
  bid: number;
  ask: number;
  last: number;
  change: number;
  changePct: number;
  volume: number;
}

export interface OrderBookLevel {
  price: number;
  size: number;
  orders: number;
}

export interface OrderBook {
  symbol: string;
  bids: OrderBookLevel[];
  asks: OrderBookLevel[];
}

export interface Order {
  id: string;
  symbol: string;
  side: 'BUY' | 'SELL';
  orderType: string;
  status: string;
  quantity: number;
  filledQuantity: number;
  price?: number;
  avgFillPrice?: number;
  createdAt: string;
}

export interface Position {
  id: string;
  symbol: string;
  direction: 'LONG' | 'SHORT';
  quantity: number;
  avgEntryPrice: number;
  currentPrice: number;
  unrealizedPnl: number;
  totalPnl: number;
  pnlPercent: number;
  stopLoss?: number;
  takeProfit?: number;
  isOpen: boolean;
}

export interface Watchlist {
  id: string;
  name: string;
  symbols: string[];
  isDefault: boolean;
}

export interface Alert {
  id: string;
  symbol: string;
  name?: string;
  alertType: string;
  condition: string;
  value: number;
  isActive: boolean;
  isTriggered: boolean;
}

export interface AISignal {
  id: string;
  symbol: string;
  signalType: 'LONG' | 'SHORT' | 'NEUTRAL';
  confidenceScore: number;
  entryPrice?: number;
  targetPrice?: number;
  stopLoss?: number;
  timeframe?: string;
  strategy?: string;
  xaiExplanation?: Record<string, any>;
}

export interface PortfolioSummary {
  totalValue: number;
  cashBalance: number;
  invested: number;
  unrealizedPnl: number;
  totalPnl: number;
  totalReturnPct: number;
  dailyPnl: number;
  buyingPower: number;
  positionsCount: number;
}

export interface SMCData {
  orderBlocks: any[];
  fairValueGaps: any[];
  liquidityZones: any[];
  marketStructure: any;
  premiumDiscountZones: any[];
  breakerBlocks: any[];
  mitigationBlocks: any[];
}
