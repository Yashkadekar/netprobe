import React, { useState, useRef, useEffect } from 'react'
import { Play, Square, RefreshCw, Target, CheckCircle2, Loader2, Clock, AlertCircle, Download, Search, Filter, Trash2, ChevronDown } from 'lucide-react'
import { startScan } from '../api'
import { wsClient } from '../websocket/ws_client'
import { useJobStore } from '../store/job_store'

interface LogEntry {
  timestamp: string
  module: string
  severity: 'INFO' | 'WARNING' | 'ERROR' | 'SUCCESS'
  message: string
}

interface ModuleStatus {
  name: string
  status: 'waiting' | 'running' | 'completed' | 'error'
  duration?: string
  task?: string
}

const INITIAL_MODULES: ModuleStatus[] = [
  { name: 'ASN Intelligence', status: 'waiting' },
  { name: 'Network Discovery', status: 'waiting' },
  { name: 'Surveillance & IoT Inventory', status: 'waiting' },
  { name: 'Wireless Assessment', status: 'waiting' },
  { name: 'AI Intelligence Engine', status: 'waiting' },
  { name: 'Report Generation', status: 'waiting' },
]

const statusColors: Record<string, string> = {
  INFO: 'text-cyan-400',
  WARNING: 'text-amber-400',
  ERROR: 'text-rose-400',
  SUCCESS: 'text-emerald-400',
}

const moduleStatusIcon = (status: ModuleStatus['status']) => {
  switch (status) {
    case 'completed': return <CheckCircle2 size={16} className="text-emerald-400" />
    case 'running': return <Loader2 size={16} className="text-cyan-400 animate-spin" />
    case 'error': return <AlertCircle size={16} className="text-rose-400" />
    default: return <Clock size={16} className="text-slate-600" />
  }
}

export default function ScanCenter() {
  const [target, setTarget] = useState('192.168.1.0/24')
  const [scanning, setScanning] = useState(false)
  const [modules, setModules] = useState<ModuleStatus[]>(INITIAL_MODULES)
  const [logs, setLogs] = useState<LogEntry[]>([])
  const [logFilter, setLogFilter] = useState('')
  const [result, setResult] = useState<any>(null)
  const logRef = useRef<HTMLDivElement>(null)

  const jobs = useJobStore(s => s.jobs)
  const addJob = useJobStore(s => s.addJob)

  useEffect(() => {
    wsClient.connect()
    const unsubscribe = wsClient.subscribe('message', (msg) => {
      if (msg.message) {
        setLogs(prev => [
          ...prev,
          {
            timestamp: msg.timestamp || new Date().toISOString(),
            module: msg.module || 'FastAPI Gateway',
            severity: msg.severity || 'INFO',
            message: msg.message
          }
        ])
      }
    })
    return () => unsubscribe()
  }, [])

  useEffect(() => {
    if (logRef.current) {
      logRef.current.scrollTop = logRef.current.scrollHeight
    }
  }, [logs])

  const executeScan = async () => {
    if (!target.trim()) return
    setScanning(true)
    setLogs([])
    setResult(null)
    setModules(INITIAL_MODULES.map(m => ({ ...m, status: 'running', task: 'Executing API pipeline...' })))

    try {
      const res = await startScan(target)
      setResult(res)
      setModules(INITIAL_MODULES.map(m => ({ ...m, status: 'completed', duration: '0.12s' })))

      if (res.job_id) {
        addJob({
          job_id: res.job_id,
          target,
          date: new Date().toISOString().replace('T', ' ').substring(0, 16),
          assets: res.total_assets_discovered || 0,
          risk: res.overall_risk_score || 0,
          status: 'COMPLETED'
        })
      }
    } catch (err: any) {
      console.warn('[SCAN CENTER] Execution error:', err)
      setModules(INITIAL_MODULES.map(m => ({ ...m, status: 'error' })))
    }
    setScanning(false)
  }

  const filteredLogs = logs.filter(l =>
    !logFilter || l.message.toLowerCase().includes(logFilter.toLowerCase()) || l.module.toLowerCase().includes(logFilter.toLowerCase())
  )

  const downloadLogs = () => {
    const txt = logs.map(l => `[${l.timestamp}] [${l.module}] [${l.severity}] ${l.message}`).join('\n')
    const blob = new Blob([txt], { type: 'text/plain' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a'); a.href = url; a.download = `cybershield-scan-logs-${Date.now()}.txt`; a.click()
  }

  return (
    <div className="p-6 space-y-6">
      {/* Scan Target Input */}
      <div className="glass-card rounded-2xl p-6 border border-white/5">
        <h2 className="text-base font-semibold text-white mb-1 flex items-center gap-2">
          <Target size={18} className="text-cyan-400" />
          Authorized Scan Target
        </h2>
        <p className="text-xs text-slate-500 mb-4">Enter an authorized target: IPv4, IPv6, CIDR notation, or ASN number</p>

        <div className="flex flex-col sm:flex-row gap-3">
          <div className="relative flex-1">
            <input
              type="text"
              value={target}
              onChange={e => setTarget(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && !scanning && executeScan()}
              placeholder="e.g. 192.168.1.0/24 or AS15169"
              className="w-full bg-slate-900/80 border border-slate-700 rounded-xl px-4 py-3 text-sm text-slate-100 placeholder-slate-600 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500/30 font-mono transition-all"
              disabled={scanning}
            />
            {target && !scanning && (
              <button onClick={() => setTarget('')} className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-600 hover:text-slate-400">
                <Trash2 size={14} />
              </button>
            )}
          </div>
          <div className="flex gap-2">
            <button
              onClick={executeScan}
              disabled={scanning || !target.trim()}
              className="flex items-center gap-2 px-5 py-3 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-sm font-semibold rounded-xl disabled:opacity-40 hover:from-cyan-400 hover:to-indigo-500 transition-all shadow-lg shadow-cyan-500/20"
            >
              {scanning ? <Loader2 size={16} className="animate-spin" /> : <Play size={16} />}
              {scanning ? 'Executing Scan...' : 'Start Scan'}
            </button>
          </div>
        </div>

        {/* Result Banner */}
        {result && (
          <div className="mt-4 p-4 bg-emerald-500/10 border border-emerald-500/30 rounded-xl flex items-center gap-3">
            <CheckCircle2 size={18} className="text-emerald-400 flex-shrink-0" />
            <div className="text-sm">
              <span className="text-emerald-400 font-semibold">Scan Complete</span>
              <span className="text-slate-400"> — Job <span className="font-mono text-cyan-400">{result.job_id}</span> • {result.total_assets_discovered} assets discovered • Risk: <span className="text-emerald-400 font-bold">{result.overall_risk_score}/100</span></span>
            </div>
          </div>
        )}
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        {/* Live Pipeline Monitor */}
        <div className="glass-card rounded-xl border border-white/5 p-5">
          <h3 className="text-sm font-semibold text-slate-200 mb-4 flex items-center gap-2">
            <RefreshCw size={14} className={`${scanning ? 'text-cyan-400 animate-spin' : 'text-slate-500'}`} />
            Live Microservice Pipeline Monitor
          </h3>
          <div className="space-y-3">
            {modules.map((mod, i) => (
              <div key={i} className={`flex items-start gap-3 p-3 rounded-lg border transition-all duration-300 ${
                mod.status === 'running' ? 'border-cyan-500/40 bg-cyan-500/5' :
                mod.status === 'completed' ? 'border-emerald-500/20 bg-emerald-500/5' :
                'border-slate-800 bg-slate-900/40'
              }`}>
                <div className="mt-0.5 flex-shrink-0">{moduleStatusIcon(mod.status)}</div>
                <div className="flex-1 min-w-0">
                  <div className="text-xs font-medium text-slate-200">{mod.name}</div>
                  <div className="text-[10px] text-slate-500 mt-0.5 font-mono">
                    {mod.status === 'completed' ? `Completed` :
                     mod.status === 'running' ? mod.task || 'Running...' :
                     'Queued'}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Live Log Viewer */}
        <div className="xl:col-span-2 glass-card rounded-xl border border-white/5 flex flex-col">
          <div className="flex items-center justify-between p-4 border-b border-white/5">
            <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
              <div className={`w-2 h-2 rounded-full ${scanning ? 'bg-cyan-400 animate-pulse' : 'bg-slate-600'}`} />
              Live Audit Log Stream (/api/v1/ws/logs)
            </h3>
            <div className="flex items-center gap-2">
              <div className="relative">
                <Search size={12} className="absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-500" />
                <input
                  type="text"
                  value={logFilter}
                  onChange={e => setLogFilter(e.target.value)}
                  placeholder="Filter logs..."
                  className="pl-7 pr-3 py-1.5 bg-slate-900 border border-slate-700 rounded-lg text-xs text-slate-300 focus:outline-none focus:border-cyan-500 w-36"
                />
              </div>
              {logs.length > 0 && (
                <button onClick={downloadLogs} className="p-1.5 text-slate-500 hover:text-cyan-400 hover:bg-cyan-500/10 rounded-lg transition-colors">
                  <Download size={14} />
                </button>
              )}
            </div>
          </div>

          <div ref={logRef} className="flex-1 overflow-y-auto p-4 font-mono text-xs space-y-1.5 min-h-[300px] max-h-[400px]">
            {filteredLogs.length === 0 ? (
              <div className="flex flex-col items-center justify-center h-full text-slate-600 gap-2 py-16">
                <Play size={28} />
                <span>Execute scan to view real-time WebSocket log feed</span>
              </div>
            ) : filteredLogs.map((log, i) => (
              <div key={i} className="flex gap-2 items-start group hover:bg-white/2 rounded px-1 -mx-1">
                <span className="text-slate-700 flex-shrink-0 text-[10px] mt-0.5">{log.timestamp.substring(11, 19)}</span>
                <span className="text-indigo-400/80 flex-shrink-0 w-28 truncate">[{log.module}]</span>
                <span className={`flex-shrink-0 w-16 ${statusColors[log.severity]}`}>[{log.severity}]</span>
                <span className="text-slate-300">{log.message}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Previous Jobs Table */}
      <div className="glass-card rounded-xl border border-white/5 p-5">
        <h3 className="text-sm font-semibold text-slate-200 mb-3">Scan Job History</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-xs">
            <thead>
              <tr className="text-slate-500 border-b border-white/5">
                {['Job ID', 'Target', 'Date', 'Assets', 'Risk Score', 'Status'].map(h => (
                  <th key={h} className="px-4 py-3 text-left font-medium">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {jobs.map(job => (
                <tr key={job.job_id} className="border-b border-white/3 hover:bg-white/3 transition-colors">
                  <td className="px-4 py-3 font-mono text-cyan-400">{job.job_id}</td>
                  <td className="px-4 py-3 font-mono text-slate-300">{job.target}</td>
                  <td className="px-4 py-3 text-slate-500">{job.date}</td>
                  <td className="px-4 py-3 text-slate-300">{job.assets}</td>
                  <td className="px-4 py-3 font-mono font-bold text-emerald-400">{job.risk}</td>
                  <td className="px-4 py-3">
                    <span className="px-2 py-0.5 bg-emerald-500/10 text-emerald-400 rounded-full text-[10px] border border-emerald-500/20">
                      {job.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
