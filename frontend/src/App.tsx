import { Routes, Route, Navigate } from 'react-router-dom';
import { useAuthStore } from '@/store/authStore';
import Layout from '@/components/common/Layout';
import Dashboard from '@/pages/Dashboard';
import Trading from '@/pages/Trading';
import Analytics from '@/pages/Analytics';
import Portfolio from '@/pages/Portfolio';
import AIAssistant from '@/pages/AIAssistant';
import Watchlists from '@/pages/Watchlists';
import Alerts from '@/pages/Alerts';
import Journal from '@/pages/Journal';
import Settings from '@/pages/Settings';
import Login from '@/pages/Login';
import { useEffect } from 'react';

function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { isAuthenticated } = useAuthStore();
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  return <>{children}</>;
}

export default function App() {
  const { checkAuth } = useAuthStore();

  useEffect(() => { checkAuth(); }, [checkAuth]);

  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/" element={<ProtectedRoute><Layout /></ProtectedRoute>}>
        <Route index element={<Dashboard />} />
        <Route path="trading" element={<Trading />} />
        <Route path="analytics" element={<Analytics />} />
        <Route path="portfolio" element={<Portfolio />} />
        <Route path="ai-assistant" element={<AIAssistant />} />
        <Route path="watchlists" element={<Watchlists />} />
        <Route path="alerts" element={<Alerts />} />
        <Route path="journal" element={<Journal />} />
        <Route path="settings" element={<Settings />} />
      </Route>
    </Routes>
  );
}
