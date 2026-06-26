import { useState } from 'react';

export default function Settings() {
  return (
    <div className="space-y-6 max-w-2xl">
      <h1 className="text-2xl font-bold">Settings</h1>

      <div className="card">
        <div className="card-header">Account</div>
        <div className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="text-xs text-market-text-secondary">Display Name</label>
              <input className="input" defaultValue="Trader" />
            </div>
            <div>
              <label className="text-xs text-market-text-secondary">Email</label>
              <input className="input" defaultValue="trader@titan.com" />
            </div>
          </div>
        </div>
      </div>

      <div className="card">
        <div className="card-header">Preferences</div>
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-sm">Dark Mode</span>
            <div className="w-10 h-5 bg-primary-600 rounded-full relative cursor-pointer">
              <div className="w-4 h-4 bg-white rounded-full absolute right-0.5 top-0.5" />
            </div>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-sm">Sound Alerts</span>
            <div className="w-10 h-5 bg-market-surface rounded-full relative cursor-pointer">
              <div className="w-4 h-4 bg-market-text-secondary rounded-full absolute left-0.5 top-0.5" />
            </div>
          </div>
          <div>
            <label className="text-xs text-market-text-secondary">Default Timeframe</label>
            <select className="input" defaultValue="1d">
              <option value="1m">1 Minute</option>
              <option value="5m">5 Minutes</option>
              <option value="1h">1 Hour</option>
              <option value="1d">1 Day</option>
            </select>
          </div>
        </div>
      </div>

      <div className="card">
        <div className="card-header">Broker Connections</div>
        <div className="space-y-3">
          <div className="flex items-center justify-between p-3 bg-market-surface rounded">
            <span className="text-sm font-medium">Interactive Brokers</span>
            <span className="badge-green">Connected</span>
          </div>
          <div className="flex items-center justify-between p-3 bg-market-surface rounded">
            <span className="text-sm font-medium">Paper Trading</span>
            <span className="badge-green">Active</span>
          </div>
        </div>
      </div>
    </div>
  );
}
