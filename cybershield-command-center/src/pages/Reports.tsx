import React, { useEffect, useState } from 'react'
import { FileText, Download, FileJson, Table, Code2, GitBranch, Clock, CheckCircle2 } from 'lucide-react'
import { apiClient } from '../api/client'

interface Report {
  id: string
  name: string
  format: string
  date: string
}

const REPORT_TYPES = [
  { format: 'PDF', icon: <FileText size={20} className="text-rose-400" />, label: 'Executive PDF', desc: 'Publication-ready executive security report', bg: 'from-rose-500/10 to-rose-500/5', border: 'border-rose-500/20', color: 'rose-400', endpoint: '/reports/DISC-REPORT-001/pdf' },
  { format: 'JSON', icon: <FileJson size={20} className="text-cyan-400" />, label: 'JSON Report', desc: 'Machine-readable full intelligence report', bg: 'from-cyan-500/10 to-cyan-500/5', border: 'border-cyan-500/20', color: 'cyan-400', endpoint: '/reports/DISC-REPORT-001/json' },
  { format: 'CSV', icon: <Table size={20} className="text-emerald-400" />, label: 'CSV Inventory', desc: 'Flat-file asset inventory for SIEM import', bg: 'from-emerald-500/10 to-emerald-500/5', border: 'border-emerald-500/20', color: 'emerald-400', endpoint: '/reports/csv' },
  { format: 'GraphML', icon: <GitBranch size={20} className="text-violet-400" />, label: 'GraphML Topology', desc: 'Network topology for yEd and Gephi', bg: 'from-violet-500/10 to-violet-500/5', border: 'border-violet-500/20', color: 'violet-400', endpoint: '/topology/graphml' },
  { format: 'Mermaid', icon: <Code2 size={20} className="text-indigo-400" />, label: 'Mermaid Diagram', desc: 'Copy-paste diagram for Confluence, Notion', bg: 'from-indigo-500/10 to-indigo-500/5', border: 'border-indigo-500/20', color: 'indigo-400', endpoint: '/topology/mermaid' },
]

export default function Reports() {
  const [history, setHistory] = useState<Report[]>([])
  const [downloading, setDownloading] = useState<string | null>(null)

  const fetchReportsList = async () => {
    try {
      const res = await apiClient.get<Report[]>('/reports')
      if (Array.isArray(res.data)) {
        setHistory(res.data)
      }
    } catch (err) {
      console.warn('[REPORTS] Error fetching reports history:', err)
    }
  }

  useEffect(() => { fetchReportsList() }, [])

  const handleDownload = async (endpoint: string, format: string) => {
    setDownloading(format)
    try {
      const res = await apiClient.get(endpoint, { responseType: 'blob' })
      const contentType = String(res.headers['content-type'] || 'application/octet-stream')
      const blob = new Blob([res.data], { type: contentType })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `CyberShield-Report.${format.toLowerCase()}`
      a.click()
    } catch (e) {
      console.warn('API Download error:', e)
    }
    setTimeout(() => setDownloading(null), 1200)
  }

  const formatColor: Record<string, string> = {
    PDF: 'text-rose-400', CSV: 'text-emerald-400', JSON: 'text-cyan-400', GraphML: 'text-violet-400', Mermaid: 'text-indigo-400'
  }

  return (
    <div className="p-6 space-y-6">
      {/* Download Cards */}
      <div>
        <h2 className="text-sm font-semibold text-slate-200 mb-4 flex items-center gap-2">
          <Download size={15} className="text-cyan-400" />
          Generate & Download Reports
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-5 gap-4">
          {REPORT_TYPES.map(rt => (
            <button
              key={rt.format}
              onClick={() => handleDownload(rt.endpoint, rt.format)}
              className={`glass-card p-5 rounded-xl border ${rt.border} bg-gradient-to-br ${rt.bg} hover:scale-[1.02] transition-all duration-200 text-left group`}
            >
              <div className="mb-3 group-hover:scale-110 transition-transform">{rt.icon}</div>
              <div className="text-sm font-semibold text-slate-200 mb-1">{rt.label}</div>
              <div className="text-xs text-slate-500 leading-relaxed mb-3">{rt.desc}</div>
              <div className={`flex items-center gap-2 text-xs font-medium ${formatColor[rt.format]}`}>
                {downloading === rt.format ? (
                  <><div className="w-3 h-3 border border-current border-t-transparent rounded-full animate-spin" /> Downloading...</>
                ) : (
                  <><Download size={12} /> Download {rt.format}</>
                )}
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Report History */}
      <div className="glass-card rounded-xl border border-white/5">
        <div className="flex items-center justify-between p-5 border-b border-white/5">
          <h3 className="text-sm font-semibold text-slate-200 flex items-center gap-2">
            <Clock size={14} className="text-slate-400" />
            Report History
          </h3>
          <span className="text-xs text-slate-500">{history.length} reports</span>
        </div>
        <div className="divide-y divide-white/5">
          {history.map((report, i) => (
            <div key={i} className="flex items-center justify-between gap-4 px-5 py-3.5 hover:bg-white/2 transition-colors">
              <div className="flex items-center gap-3 min-w-0">
                <CheckCircle2 size={14} className="text-emerald-400 flex-shrink-0" />
                <div className="min-w-0">
                  <div className="text-sm text-slate-300 truncate">{report.name}</div>
                  <div className="text-xs text-slate-600 font-mono mt-0.5">{report.date}</div>
                </div>
              </div>
              <div className="flex items-center gap-3 flex-shrink-0">
                <span className={`text-[10px] font-semibold ${formatColor[report.format] || 'text-slate-400'}`}>{report.format}</span>
                <button
                  onClick={() => handleDownload(`/reports/${report.id}/pdf`, report.format)}
                  className="p-1.5 text-slate-500 hover:text-cyan-400 hover:bg-cyan-500/10 rounded-lg transition-colors"
                >
                  <Download size={13} />
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
