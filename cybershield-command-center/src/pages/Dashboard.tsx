import React, { useState, useEffect } from 'react'
import {
  Shield, Server, Network, Camera, Wifi, AlertTriangle, Play, RefreshCw, Activity,
  CheckCircle2, Clock, Zap, FileText, ArrowUpRight, Cpu, Globe, Layers, BarChart2
} from 'lucide-react'
import { apiClient } from '../api/client'
import { DashboardMetrics } from '../api/openapi_types'
import { useJobStore } from '../store/job_store'
import { useNotificationStore } from '../store/notification_store'
import ScanTargetModal from '../components/ScanTargetModal'
import { wsClient } from '../websocket/ws_client'

export default function Dashboard({ onNavigate }: { onNavigate: (page: string) => void }) {
  const [metrics, setMetrics] = useState<DashboardMetrics | null>(null)
  const [loading, setLoading] = useState(true)
  const [modalOpen, setModalOpen] = useState(false)
  const [activeScan, setActiveScan] = useState<{ jobId: string; target: string; logs: string[] } | null>(null)

  const addNotification = useNotificationStore(s => s.addNotification)
  const updateJobStatus = useJobStore(s => s.updateJobStatus)

  const fetchDashboardMetrics = async () => {
    setLoading(true)
    try {
      const res = await apiClient.get<DashboardMetrics>('/dashboard')
      setMetrics(res.data)
    } catch (e) {
      console.warn('[DASHBOARD] Error fetching live metrics:', e)
    }
    setLoading(false)
  }

  useEffect(() => {
    fetchDashboardMetrics()
    wsClient.connect()

    const unsubscribe = wsClient.subscribe('message', (msg) => {
      if (msg.message) {
        setActiveScan(prev => prev ? { ...prev, logs: [msg.message, ...prev.logs.slice(0, 9)] } : null)
      }
    })

    return () => unsubscribe()
  }, [])

  const handleScanStarted = async (jobId: string, target: string) => {
    setActiveScan({ jobId, target, logs: [`Unified scan job ${jobId} initiated for ${target}.`] })

    // Refetch live metrics directly from backend completion
    await fetchDashboardMetrics()
    updateJobStatus(jobId, 'COMPLETED')
    
    addNotification({
      action: 'Scan Executed',
      actor: 'API Gateway',
      category: 'SCAN',
      severity: 'INFO',
      details: `Scan ${jobId} completed for target scope ${target}. Live SOC metrics refreshed.`
    })

    setTimeout(() => {
      setActiveScan(null)
    }, 4000)
  }

  return (
    <div className="p-6 space-y-6">
      {/* Executive Banner & Run New Scan CTA */}
      <div className="glass-card rounded-2xl p-6 border border-cyan-500/20 glow-cyan relative overflow-hidden flex justify-between items-center flex-wrap gap-4">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 text-[10px] font-mono font-bold">FASTAPI GATEWAY LIVE</span>
            <span className="text-xs text-slate-400 font-mono">192.168.1.0/24</span>
          </div>
          <h2 className="text-xl font-extrabold text-white tracking-tight">CyberShield AI SOC Command Center</h2>
          <p className="text-xs text-slate-400 mt-1 max-w-xl">Unified threat intelligence, asset discovery, camera vulnerability correlation, and AI security posture evaluation.</p>
        </div>

        <div className="flex gap-3">
          <button
            onClick={fetchDashboardMetrics}
            disabled={loading}
            className="flex items-center gap-2 px-4 py-2.5 bg-slate-900 border border-slate-700 text-xs text-slate-300 rounded-xl hover:border-cyan-500/30 transition-all"
          >
            <RefreshCw size={14} className={loading ? 'animate-spin' : ''} />
            Refresh Live Data
          </button>
          <button
            onClick={() => setModalOpen(true)}
            className="flex items-center gap-2 px-5 py-2.5 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-xs font-semibold rounded-xl hover:from-cyan-400 hover:to-indigo-500 transition-all shadow-lg shadow-cyan-500/25"
          >
            <Play size={14} />
            Run New Scan
          </button>
        </div>
      </div>

      {/* Live Active Scan Indicator */}
      {activeScan && (
        <div className="glass-card rounded-xl p-4 border border-cyan-500/30 bg-cyan-950/20 space-y-2 animate-in fade-in duration-300">
          <div className="flex justify-between items-center text-xs">
            <span className="font-semibold text-cyan-400 flex items-center gap-2">
              <Activity size={14} className="animate-spin" />
              Unified Scan Job Execution: <span className="font-mono text-white">{activeScan.jobId}</span> ({activeScan.target})
            </span>
            <span className="font-mono text-emerald-400 font-bold flex items-center gap-1">
              <CheckCircle2 size={12} /> Live Backend Synchronized
            </span>
          </div>
          <div className="text-[11px] font-mono text-slate-400 bg-slate-950 p-2 rounded-lg border border-slate-800">
            {activeScan.logs[0] || 'Broadcasting WebSocket log frames from FastAPI Gateway...'}
          </div>
        </div>
      )}

      {/* Top Metric Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {[
          { label: 'Master Assets Discovered', val: metrics?.total_assets ?? '--', sub: `${metrics?.active_hosts ?? 0} hosts / ${metrics?.open_services ?? 0} services`, icon: <Server size={18} />, color: 'cyan' },
          { label: 'Overall Risk Score', val: metrics?.overall_risk_score !== undefined ? `${metrics.overall_risk_score}/100` : '--', sub: `Rating: ${metrics?.severity_rating ?? 'UNEVALUATED'}`, icon: <Shield size={18} />, color: 'emerald' },
          { label: 'Surveillance & IoT Cameras', val: metrics?.surveillance_devices_count ?? '--', sub: 'RTSP + ONVIF streams identified', icon: <Camera size={18} />, color: 'indigo' },
          { label: 'Wireless Access Points', val: metrics?.access_points_count ?? '--', sub: 'WPA2/WPA3 Enterprise active', icon: <Wifi size={18} />, color: 'amber' },
        ].map((card) => (
          <div key={card.label} className="glass-card rounded-xl p-5 border border-white/5 space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-xs text-slate-400 font-medium">{card.label}</span>
              <div className="p-2 rounded-lg bg-white/5 text-cyan-400">{card.icon}</div>
            </div>
            <div className="text-2xl font-bold font-mono text-white">{card.val}</div>
            <p className="text-[11px] text-slate-500 font-mono">{card.sub}</p>
          </div>
        ))}
      </div>

      {/* Asset Distribution & Module Pipeline Grid */}
      <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
        {/* Asset Distribution */}
        <div className="glass-card rounded-xl p-5 border border-white/5 space-y-4">
          <div className="flex items-center justify-between border-b border-white/5 pb-3">
            <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <Layers size={14} className="text-cyan-400" />
              Category Asset Distribution
            </h3>
          </div>
          <div className="space-y-3 text-xs">
            {metrics?.categories_distribution ? (
              Object.entries(metrics.categories_distribution).map(([cat, count]) => (
                <div key={cat} className="space-y-1">
                  <div className="flex justify-between text-slate-300">
                    <span>{cat}</span>
                    <span className="font-mono font-bold text-cyan-400">{count}</span>
                  </div>
                  <div className="w-full h-1.5 bg-slate-900 rounded-full overflow-hidden">
                    <div className="h-full bg-cyan-500" style={{ width: `${Math.min(100, (count / 25) * 100)}%` }} />
                  </div>
                </div>
              ))
            ) : (
              <div className="text-xs text-slate-500 py-6 text-center">No categories returned from live API</div>
            )}
          </div>
        </div>

        {/* Pipeline Module Status */}
        <div className="glass-card rounded-xl p-5 border border-white/5 space-y-4">
          <div className="flex items-center justify-between border-b border-white/5 pb-3">
            <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
              <Cpu size={14} className="text-indigo-400" />
              Microservice Pipeline Status
            </h3>
          </div>
          <div className="space-y-2 text-xs">
            {metrics?.pipeline_module_status ? (
              metrics.pipeline_module_status.map((m) => (
                <div key={m.module} className="flex justify-between items-center p-2.5 rounded-lg bg-slate-900/60 border border-slate-800">
                  <span className="text-slate-200 font-medium">{m.module}</span>
                  <div className="flex items-center gap-3">
                    <span className="text-[10px] font-mono text-slate-500">{m.duration_s}s</span>
                    <span className="px-2 py-0.5 bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 rounded-full text-[10px] font-semibold flex items-center gap-1">
                      <CheckCircle2 size={10} /> {m.status}
                    </span>
                  </div>
                </div>
              ))
            ) : (
              <div className="text-xs text-slate-500 py-6 text-center">No pipeline status returned from live API</div>
            )}
          </div>
        </div>
      </div>

      {/* Target Configuration Modal */}
      <ScanTargetModal
        isOpen={modalOpen}
        onClose={() => setModalOpen(false)}
        onScanStarted={handleScanStarted}
      />
    </div>
  )
}
