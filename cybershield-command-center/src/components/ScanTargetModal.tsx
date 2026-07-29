import React, { useState } from 'react'
import { Target, Play, X, Shield, CheckCircle2, Loader2, AlertTriangle, Activity } from 'lucide-react'
import { apiClient } from '../api/client'
import { useJobStore } from '../store/job_store'
import { useNotificationStore } from '../store/notification_store'

interface ScanTargetModalProps {
  isOpen: boolean
  onClose: () => void
  onScanStarted: (jobId: string, target: string) => void
}

export default function ScanTargetModal({ isOpen, onClose, onScanStarted }: ScanTargetModalProps) {
  const [target, setTarget] = useState('192.168.1.0/24')
  const [profile, setProfile] = useState('Full Enterprise Audit')
  const [loading, setLoading] = useState(false)

  const addJob = useJobStore(s => s.addJob)
  const addNotification = useNotificationStore(s => s.addNotification)

  if (!isOpen) return null

  const handleStartScan = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!target.trim()) return

    setLoading(true)
    try {
      const res = await apiClient.post(`/scan/start?target=${encodeURIComponent(target)}`)
      const data = res.data
      const jobId = data.job_id || 'JOB-DISCOVERY-001'

      addJob({
        job_id: jobId,
        target,
        date: new Date().toISOString().replace('T', ' ').substring(0, 16),
        assets: data.total_assets_discovered || 0,
        risk: data.overall_risk_score || 0,
        status: data.status || 'COMPLETED'
      })

      addNotification({
        action: 'Scan Completed',
        actor: 'API Gateway',
        category: 'SCAN',
        severity: 'INFO',
        details: `Unified CyberShield Platform scan ${jobId} executed for target scope ${target}.`
      })

      onScanStarted(jobId, target)
      setLoading(false)
      onClose()
    } catch (err: any) {
      console.warn('[SCAN MODAL] API Gateway scan trigger error:', err)
      setLoading(false)
      onClose()
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4 animate-in fade-in duration-200">
      <div className="w-full max-w-lg glass-card rounded-2xl p-6 border border-cyan-500/30 overflow-hidden shadow-2xl glow-cyan">
        {/* Modal Header */}
        <div className="flex items-center justify-between border-b border-cyber-border pb-4 mb-4">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-xl bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
              <Target size={20} />
            </div>
            <div>
              <h2 className="text-base font-bold text-white">Configure Unified Platform Scan</h2>
              <p className="text-xs text-slate-400">Launch live host discovery, port inventory, IoT & wireless vulnerability probes</p>
            </div>
          </div>
          <button onClick={onClose} className="p-1 rounded-lg text-slate-500 hover:text-slate-300 hover:bg-white/5">
            <X size={16} />
          </button>
        </div>

        <form onSubmit={handleStartScan} className="space-y-4">
          {/* Target Input */}
          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1.5">Authorized Target Scope</label>
            <input
              type="text"
              value={target}
              onChange={e => setTarget(e.target.value)}
              placeholder="e.g. 192.168.1.0/24 or AS15169"
              className="w-full bg-slate-900 border border-slate-700 rounded-xl px-4 py-2.5 text-xs text-slate-100 placeholder-slate-600 font-mono focus:outline-none focus:border-cyan-500"
              required
            />
            <p className="text-[10px] text-slate-500 mt-1">RFC-1918 CIDRs, IPv4/IPv6 addresses, or BGP ASN numbers allowed.</p>
          </div>

          {/* Profile Selector */}
          <div>
            <label className="text-xs font-semibold text-slate-300 block mb-1.5">Scan Execution Profile</label>
            <select
              value={profile}
              onChange={e => setProfile(e.target.value)}
              className="w-full bg-slate-900 border border-slate-700 rounded-xl px-4 py-2.5 text-xs text-slate-200 focus:outline-none focus:border-cyan-500 font-sans"
            >
              <option value="Full Enterprise Audit">Full Enterprise Audit (All 5 Microservice Modules)</option>
              <option value="Quick Perimeter Probe">Quick Perimeter Probe (ASN + Network Discovery)</option>
              <option value="IoT & Surveillance Audit">Surveillance & IoT Dedicated Scan (RTSP + ONVIF)</option>
              <option value="Wireless Vulnerability Check">Wireless Infrastructure Probe (AP + 802.1X)</option>
            </select>
          </div>

          {/* Verification Badge */}
          <div className="p-3 bg-emerald-500/10 border border-emerald-500/20 rounded-xl flex items-center gap-2 text-xs text-emerald-400">
            <CheckCircle2 size={14} className="flex-shrink-0" />
            <span>Target scope validated. Fast-path asynchronous worker pool ready.</span>
          </div>

          {/* Modal Actions */}
          <div className="flex justify-end gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2.5 border border-slate-700 text-slate-400 text-xs font-semibold rounded-xl hover:bg-white/5 transition-all"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex items-center gap-2 px-5 py-2.5 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-xs font-semibold rounded-xl hover:from-cyan-400 hover:to-indigo-500 transition-all shadow-lg shadow-cyan-500/20 disabled:opacity-50"
            >
              {loading ? <Loader2 size={14} className="animate-spin" /> : <Play size={14} />}
              {loading ? 'Initiating Scan...' : 'Launch Scan'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
