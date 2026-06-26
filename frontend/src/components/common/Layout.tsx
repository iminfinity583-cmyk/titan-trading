import { Outlet, NavLink, useNavigate } from 'react-router-dom';
import { useAuthStore } from '@/store/authStore';
import {
  LayoutDashboard, TrendingUp, BarChart3, Wallet, Bot,
  Star, Bell, BookOpen, Settings, LogOut, ChevronDown,
  Search, Menu,
} from 'lucide-react';
import { useState } from 'react';

const navItems = [
  { to: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/trading', icon: TrendingUp, label: 'Trading' },
  { to: '/analytics', icon: BarChart3, label: 'Analytics' },
  { to: '/portfolio', icon: Wallet, label: 'Portfolio' },
  { to: '/ai-assistant', icon: Bot, label: 'AI Assistant' },
  { to: '/watchlists', icon: Star, label: 'Watchlists' },
  { to: '/alerts', icon: Bell, label: 'Alerts' },
  { to: '/journal', icon: BookOpen, label: 'Journal' },
  { to: '/settings', icon: Settings, label: 'Settings' },
];

export default function Layout() {
  const { logout, user } = useAuthStore();
  const navigate = useNavigate();
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const handleLogout = () => { logout(); navigate('/login'); };

  return (
    <div className="flex h-screen overflow-hidden">
      <aside className={`${sidebarOpen ? 'w-56' : 'w-16'} bg-market-surface border-r border-market-border flex flex-col transition-all duration-200`}>
        <div className="h-14 flex items-center px-4 border-b border-market-border">
          <button onClick={() => setSidebarOpen(!sidebarOpen)} className="text-market-text-secondary hover:text-market-text mr-3">
            <Menu size={20} />
          </button>
          {sidebarOpen && <span className="font-bold text-lg tracking-tight text-primary-400">TITAN</span>}
        </div>
        <nav className="flex-1 py-2 overflow-y-auto">
          {navItems.map(({ to, icon: Icon, label }) => (
            <NavLink
              key={to}
              to={to}
              end={to === '/'}
              className={({ isActive }) =>
                `flex items-center px-4 py-2.5 text-sm transition-colors ${
                  isActive ? 'bg-primary-600/10 text-primary-400 border-r-2 border-primary-500' : 'text-market-text-secondary hover:text-market-text hover:bg-market-card'
                }`
              }
            >
              <Icon size={18} className="shrink-0" />
              {sidebarOpen && <span className="ml-3">{label}</span>}
            </NavLink>
          ))}
        </nav>
        <div className="p-4 border-t border-market-border">
          <button onClick={handleLogout} className="flex items-center text-market-text-secondary hover:text-market-red text-sm w-full">
            <LogOut size={18} /> {sidebarOpen && <span className="ml-3">Logout</span>}
          </button>
        </div>
      </aside>
      <main className="flex-1 overflow-y-auto bg-market-bg">
        <header className="h-14 bg-market-surface border-b border-market-border flex items-center justify-between px-6">
          <div className="flex items-center gap-4">
            <div className="relative">
              <Search size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-market-text-secondary" />
              <input placeholder="Search symbols..." className="input pl-9 w-64" />
            </div>
          </div>
          <div className="flex items-center gap-4">
            <span className="text-sm text-market-text-secondary">{user?.username || 'Trader'}</span>
            <div className="w-8 h-8 rounded-full bg-primary-600 flex items-center justify-center text-sm font-medium">
              {(user?.username?.[0] || 'T').toUpperCase()}
            </div>
          </div>
        </header>
        <div className="p-6">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
