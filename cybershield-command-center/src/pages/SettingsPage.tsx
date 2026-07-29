import React, { useState } from 'react'
import { Settings, Database, RefreshCw, Server, Shield, CheckCircle2, Zap } from 'lucide-react'
import { apiClient } from '../api/client'

export default function SettingsPage() {
  const [refreshing, setRefreshing] = useState(false)
  const [msg, setMsg] = useState('')

  const handleRefresh = async () => {
    setRefreshing(true)
    try {
      await apiClient.post('/connectors/refresh')
      setMsg('Background dataset sync initiated successfully for CISA KEV and NVD!')
    } catch {
      setMsg('Failed to trigger background refresh.')
    }
    setRefreshing(false)
    setTimeout(() => setMsg(''), 4000)
  }

  return (
    <div className="p-6 space-y-6">
      <div>
        <h2 className="text-base font-bold text-white flex items-center gap-2">
          <Settings size={18} className="text-cyan-400" />
          Backend System Settings & Infrastructure Configuration
        </h2>
        <p className="text-xs text-slate-400 font-mono">FastAPI API Gateway v2.0 • SQLite/PostgreSQL Engine • Redis Cache</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="glass-card rounded-xl border border-white/5 p-5 space-y-4">
          <div className="text-xs font-mono uppercase tracking-widest text-cyan-400">Database & Caching Engine</div>
          <div className="space-y-3 text-xs">
            {[
              ['Database URL', 'sqlite+aiosqlite:///./cybershield_platform.db'],
              ['Redis Cache URL', 'redis://localhost:6379/0'],
              ['Celery Broker URL', 'redis://localhost:6379/1'],
              ['Cache TTL (Default)', '86,400 seconds (24 hours)'],
            ].map(([k, v]) => (
              <div key={k} className="flex justify-between gap-4">
                <span className="text-slate-500">{k}</span>
                <span className="text-slate-300 font-mono text-right truncate">{v}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="glass-card rounded-xl border border-white/5 p-5 space-y-4">
          <div className="text-xs font-mono uppercase tracking-widest text-indigo-400">Security & Authentication</div>
          <div className="space-y-3 text-xs">
            {[
              ['JWT Algorithm', 'HS256'],
              ['Access Token Expiration', '1,440 minutes (24 hours)'],
              ['Rate Limit', '60 requests / minute per client'],
              ['CORS Protection', 'Strict Origin Filtering Enabled'],
            ].map(([k, v]) => (
              <div key={k} className="flex justify-between gap-4">
                <span className="text-slate-500">{k}</span>
                <span className="text-slate-300 font-mono text-right truncate">{v}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Manual Dataset Sync Trigger */}
      <div className="glass-card rounded-xl border border-white/5 p-5 space-y-3">
        <h3 className="text-sm font-semibold text-white flex items-center gap-2">
          <Zap size={16} className="text-amber-400" />
          Background Intelligence Dataset Sync
        </h3>
        <p className="text-xs text-slate-400">
          Manually trigger the background scheduler to fetch the latest CISA Known Exploited Vulnerabilities catalog and NIST NVD CVE dataset.
        </p>
        <div className="flex items-center gap-3 pt-2">
          <button
            onClick={handleRefresh}
            disabled={refreshing}
            className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-amber-500 to-orange-600 text-white text-xs font-semibold rounded-xl hover:from-amber-400 hover:to-orange-500 transition-all disabled:opacity-50"
          >
            <RefreshCw size={14} className={refreshing ? 'animate-spin' : ''} />
            {refreshing ? 'Triggering Sync...' : 'Trigger Manual Intelligence Sync'}
          </button>
          {msg && <span className="text-xs text-emerald-400 font-medium flex items-center gap-1"><CheckCircle2 size={14} /> {msg}</span>}
        </div>
      </div>
    </div>
  )
}
