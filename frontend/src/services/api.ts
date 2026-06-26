import axios from 'axios';

const api = axios.create({
  baseURL: '/api/v1',
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  },
);

export const auth = {
  login: (username: string, password: string) => api.post('/auth/login', { username, password }),
  register: (data: any) => api.post('/auth/register', data),
  refresh: (refreshToken: string) => api.post('/auth/refresh', { refresh_token: refreshToken }),
  me: () => api.get('/auth/me'),
};

export const market = {
  getOHLCV: (symbol: string, timeframe = '1d', limit = 100) =>
    api.get(`/market/ohlcv/${symbol}`, { params: { timeframe, limit } }),
  getQuote: (symbol: string) => api.get(`/market/quote/${symbol}`),
  getOrderBook: (symbol: string, depth = 10) => api.get(`/market/orderbook/${symbol}`, { params: { depth } }),
  getTickers: (assetClass = 'equity') => api.get('/market/tickers', { params: { asset_class: assetClass } }),
};

export const trading = {
  placeOrder: (order: any) => api.post('/trade/order', order),
  cancelOrder: (orderId: string) => api.delete(`/trade/order/${orderId}`),
  getOrders: (params?: any) => api.get('/trade/orders', { params }),
  getPositions: () => api.get('/trade/positions'),
};

export const analysis = {
  getSMC: (symbol: string, timeframe = '1h') => api.post('/analysis/smc', { symbol, timeframe }),
  getVolumeProfile: (symbol: string, timeframe = '1d') => api.post('/analysis/volume-profile', { symbol, timeframe }),
  getOrderFlow: (symbol: string, timeframe = '1d') => api.post('/analysis/order-flow', { symbol, timeframe }),
  getIndicators: (symbol: string, indicators: string[], timeframe = '1d') =>
    api.post('/analysis/indicators', { symbol, indicators, timeframe }),
  getMarketProfile: (symbol: string, timeframe = '1d') => api.post('/analysis/market-profile', { symbol, timeframe }),
};

export const ai = {
  getSignals: (symbol: string, timeframe = '1d') => api.get('/ai/signals', { params: { symbol, timeframe } }),
  getPrediction: (data: any) => api.post('/ai/predict', data),
  getSentiment: (symbols: string[]) => api.post('/ai/sentiment', { symbols }),
  chat: (message: string, conversationId?: string) => api.post('/ai/assistant/chat', { message, conversation_id: conversationId }),
};

export const portfolio = {
  getSummary: () => api.get('/portfolio/summary'),
  getAllocation: () => api.get('/portfolio/allocation'),
  getRisk: () => api.get('/portfolio/risk'),
};

export const watchlistsApi = {
  getAll: () => api.get('/watchlists'),
  create: (data: any) => api.post('/watchlists', data),
};

export const alertsApi = {
  getAll: () => api.get('/alerts'),
  create: (data: any) => api.post('/alerts', data),
};

export const journalApi = {
  getAll: () => api.get('/journal'),
  create: (data: any) => api.post('/journal', data),
};

export const newsApi = {
  getCalendar: () => api.get('/news/calendar'),
  getHeadlines: (symbols: string) => api.get('/news/headlines', { params: { symbols } }),
};

export default api;
