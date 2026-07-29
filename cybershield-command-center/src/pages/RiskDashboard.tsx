import React, { useEffect, useState } from 'react'
import { AlertTriangle, ShieldCheck, TrendingDown, Zap, Bug, Eye, Camera, Globe, Wifi, Server } from 'lucide-react'
import { fetchRisk, fetchAnomalies } from '../api'

interface Anomaly {
  anomaly_id: string
  affected_asset: string
  anomaly_type: string
  severity: string
  anomaly_score: number
  description: string
}

interface RiskMatrix {
  overall_risk_score: number
  severity_rating: string
  anomalies_count: number
  remediation_actions: string[]
}

const VENDOR_DATA = [
  { name: 'Cisco', count: 5, pct: 32, color: '#06B6D4' },
  { name: 'Dell', count: 4, pct: 26, color: '#6366F1' },
  { name: 'Hikvision', count: 3, pct: 19, color: '#F43F5E' },
  { name: 'HPE', count: 2, pct: 13, color: '#8B5CF6' },
  { name: 'Other', count: 2, pct: 10, color: '#475569' },
]

const OS_DATA = [
  { name: 'Linux', count: 8, pct: 44, color: '#10B981' },
  { name: 'Windows', count: 5, pct: 28, color: '#06B6D4' },
  { name: 'Cisco IOS', count: 2, pct: 11, color: '#6366F1' },
  { name: 'Embedded', count: 3, pct: 17, color: '#F59E0B' },
]

const severityColors: Record<string, string> = {
  CRITICAL: 'text-rose-400 bg-rose-500/10 border-rose-500/30',
  HIGH: 'text-orange-400 bg-orange-500/10 border-orange-500/30',
  MEDIUM: 'text-amber-400 bg-amber-500/10 border-amber-500/30',
  LOW: 'text-emerald-400 bg-emerald-500/10 border-emerald-500/30',
}

function HorizontalBar({ label, pct, color }: { label: string; pct: number; color: string }) {
  return (
    <div>
      <div className="flex justify-between text-xs mb-1">
        <span className="text-slate-400">{label}</span>
        <span className="text-slate-500 font-mono">{pct}%</span>
      </div>
      <div className="h-1.5 bg-slate-800 rounded-full">
        <div className="h-full rounded-full transition-all duration-700" style={{ width: `${pct}%`, background: color }} />
      </div>
    </div>
  )
}

export default function RiskDashboard() {
  const [risk, setRisk] = useState<RiskMatrix | null>(null)
  const [anomalies, setAnomalies] = useState<Anomaly[]>([])

  useEffect(() => {
    fetchRisk().then(data => { if (data?.overall_risk_score !== undefined) setRisk(data) }).catch(() => {})
    fetchAnomalies().then(data => { if (Array.isArray(data)) setAnomalies(data) }).catch(() => {})
  }, [])

  const criticalCount = anomalies.filter(a => a.severity === 'CRITICAL').length
  const highCount = anomalies.filter(a => a.severity === 'HIGH').length
  const medCount = anomalies.filter(a => a.severity === 'MEDIUM').length

  return (
    <div className="p-6 space-y-6">
      {/* Risk Score Hero */}
      <div className="glass-card rounded-2xl p-6 border border-emerald-500/20 relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-emerald-500/5 to-transparent" />
        <div className="relative flex flex-wrap items-center gap-8">
          {/* Circular Score */}
          <div className="flex flex-col items-center">
            <div className="relative w-28 h-28">
              <svg className="w-full h-full -rotate-90" viewBox="0 0 100 100">
                <circle cx="50" cy="50" r="42" fill="none" stroke="#1e293b" strokeWidth="8" />
                <circle cx="50" cy="50" r="42" fill="none" stroke="#10B981" strokeWidth="8" strokeLinecap="round"
                  strokeDasharray={`${((risk?.overall_risk_score ?? 0) / 100) * 263.9} 263.9`} />
              </svg>
              <div className="absolute inset-0 flex flex-col items-center justify-center">
                <span className="text-3xl font-bold font-mono text-emerald-400">{risk?.overall_risk_score ?? '--'}</span>
                <span className="text-xs text-slate-500">/100</span>
              </div>
            </div>
            <span className="mt-2 text-sm font-semibold text-emerald-400">{risk?.severity_rating ?? 'LOW'} RISK</span>
          </div>

          {/* Severity Breakdown */}
          <div className="flex gap-4">
            {[
              { label: 'Critical', count: criticalCount, color: 'rose' },
              { label: 'High', count: highCount, color: 'orange' },
              { label: 'Medium', count: medCount, color: 'amber' },
              { label: 'Low', count: Math.max(0, anomalies.length - criticalCount - highCount - medCount), color: 'emerald' },
            ].map(s => (
              <div key={s.label} className={`flex flex-col items-center px-5 py-3 bg-${s.color}-500/10 border border-${s.color}-500/20 rounded-xl`}>
                <span className={`text-3xl font-bold font-mono text-${s.color}-400`}>{s.count}</span>
                <span className={`text-xs text-${s.color}-400 font-medium mt-1`}>{s.label}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="glass-card rounded-xl border border-white/5 p-5">
          <h3 className="text-sm font-semibold text-slate-200 mb-4 flex items-center gap-2">
            <Globe size={14} className="text-indigo-400" />
            Vendor Distribution
          </h3>
          <div className="space-y-3">
            {VENDOR_DATA.map(v => <HorizontalBar key={v.name} label={v.name} pct={v.pct} color={v.color} />)}
          </div>
        </div>
        <div className="glass-card rounded-xl border border-white/5 p-5">
          <h3 className="text-sm font-semibold text-slate-200 mb-4 flex items-center gap-2">
            <Server size={14} className="text-cyan-400" />
            OS Distribution
          </h3>
          <div className="space-y-3">
            {OS_DATA.map(o => <HorizontalBar key={o.name} label={o.name} pct={o.pct} color={o.color} />)}
          </div>
        </div>
      </div>

      {/* Anomaly Findings */}
      <div className="glass-card rounded-xl border border-white/5">
        <div className="flex items-center justify-between p-5 border-b border-white/5">
          <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
            <Bug size={15} className="text-rose-400" />
            ML Anomaly Detection Findings
          </h3>
          <span className="text-xs text-slate-500">{anomalies.length} findings</span>
        </div>
        <div className="divide-y divide-white/5">
          {anomalies.map(a => (
            <div key={a.anomaly_id} className="p-4 hover:bg-white/2 transition-colors">
              <div className="flex items-start gap-3">
                <AlertTriangle size={14} className="text-rose-400 mt-0.5 flex-shrink-0" />
                <div className="flex-1 min-w-0">
                  <div className="flex items-center flex-wrap gap-2 mb-1">
                    <span className="text-sm font-semibold text-slate-200">{a.anomaly_type}</span>
                    <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-full border ${severityColors[a.severity] || 'text-slate-400'}`}>{a.severity}</span>
                    <span className="text-xs font-mono text-cyan-400">{a.affected_asset}</span>
                    <span className="text-xs text-slate-600 font-mono">CVSS {a.anomaly_score.toFixed(1)}</span>
                  </div>
                  <p className="text-xs text-slate-400 leading-relaxed">{a.description}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Remediation Actions */}
      {risk?.remediation_actions && (
        <div className="glass-card rounded-xl border border-white/5 p-5">
          <h3 className="text-sm font-semibold text-slate-200 mb-4 flex items-center gap-2">
            <ShieldCheck size={15} className="text-cyan-400" />
            Prioritized Remediation Actions
          </h3>
          <ol className="space-y-2">
            {risk.remediation_actions.map((action, i) => (
              <li key={i} className="flex items-start gap-3 text-xs">
                <span className="flex-shrink-0 w-5 h-5 rounded-full bg-cyan-500/20 text-cyan-400 font-mono font-bold flex items-center justify-center text-[10px]">{i + 1}</span>
                <span className="text-slate-400 leading-relaxed">{action}</span>
              </li>
            ))}
          </ol>
        </div>
      )}
    </div>
  )
}
