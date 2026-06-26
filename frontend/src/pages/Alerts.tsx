import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { alertsApi } from '@/services/api';
import { Bell, Plus, BellOff } from 'lucide-react';

export default function Alerts() {
  const { data: alerts } = useQuery({
    queryKey: ['alerts'],
    queryFn: () => alertsApi.getAll(),
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Alerts</h1>
        <button className="btn-primary flex items-center gap-1">
          <Plus size={16} /> New Alert
        </button>
      </div>

      <div className="space-y-2">
        {alerts?.data?.map((alert: any) => (
          <div key={alert.id} className="card flex items-center justify-between">
            <div className="flex items-center gap-4">
              {alert.isActive ? <Bell size={16} className="text-warning-400" /> : <BellOff size={16} className="text-market-text-secondary" />}
              <div>
                <span className="font-mono font-medium">{alert.symbol}</span>
                <span className="ml-2 text-sm text-market-text-secondary">
                  {alert.condition} ${alert.value}
                </span>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <span className={`badge ${alert.isActive ? 'badge-green' : 'badge-neutral'}`}>
                {alert.isActive ? 'Active' : 'Inactive'}
              </span>
            </div>
          </div>
        )) || (
          <div className="card text-center py-8 text-market-text-secondary">No alerts configured</div>
        )}
      </div>
    </div>
  );
}
