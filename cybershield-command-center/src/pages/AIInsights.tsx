import React, { useEffect, useState } from 'react'
import { Brain, RefreshCw, Shield, AlertTriangle, TrendingUp, CheckCircle2, Zap, Building2, Terminal, Scale, ChevronDown, ChevronUp } from 'lucide-react'
import { fetchAISummary } from '../api'

interface AISummaries {
  executive_summary: string
  technical_summary: string
  soc_analyst_alert: string
  compliance_summary: string
}

interface SummaryCardProps {
  icon: React.ReactNode
  title: string
  subtitle: string
  content?: string
  accent: string
}

function SummaryCard({ icon, title, subtitle, content, accent }: SummaryCardProps) {
  const [expanded, setExpanded] = useState(false)
  if (!content) {
    return (
      <div className={`glass-card rounded-xl border border-white/5 p-5 text-xs text-slate-500`}>
        <div className="flex items-center gap-2 text-slate-300 font-semibold mb-2">{icon} {title}</div>
        <span>Awaiting live LLM summary synthesis from backend...</span>
      </div>
    )
  }

  const lines = content.split('\n').filter(Boolean)
  const preview = lines.slice(0, 3).join('\n')
  const hasMore = lines.length > 3

  return (
    <div className={`glass-card rounded-xl border border-white/5 hover:border-${accent}-500/20 transition-all`}>
      <div className="p-5 border-b border-white/5">
        <div className="flex items-center gap-3">
          <div className={`p-2 rounded-lg bg-${accent}-500/10 text-${accent}-400`}>{icon}</div>
          <div>
            <div className="text-sm font-semibold text-slate-200">{title}</div>
            <div className={`text-xs text-${accent}-400`}>{subtitle}</div>
          </div>
        </div>
      </div>
      <div className="p-5">
        <div className="text-sm text-slate-400 leading-relaxed whitespace-pre-line">
          {expanded ? content : preview}
          {!expanded && hasMore && '...'}
        </div>
        {hasMore && (
          <button
            onClick={() => setExpanded(!expanded)}
            className={`mt-3 flex items-center gap-1 text-xs text-${accent}-400 hover:text-${accent}-300 transition-colors`}
          >
            {expanded ? <><ChevronUp size={12} /> Show less</> : <><ChevronDown size={12} /> Read full analysis</>}
          </button>
        )}
      </div>
    </div>
  )
}

export default function AIInsights() {
  const [summaries, setSummaries] = useState<AISummaries | null>(null)
  const [loading, setLoading] = useState(true)
  const [regenerating, setRegenerating] = useState(false)
  const [target, setTarget] = useState('192.168.1.0/24')

  const loadSummaries = async () => {
    setLoading(true)
    try {
      const data = await fetchAISummary(target)
      if (data?.executive_summary) setSummaries(data)
    } catch (err) {
      console.warn('[AI INSIGHTS] Error loading AI summary from backend:', err)
    }
    setLoading(false)
  }

  const regenerate = async () => {
    setRegenerating(true)
    await loadSummaries()
    setRegenerating(false)
  }

  useEffect(() => { loadSummaries() }, [])

  return (
    <div className="p-6 space-y-6">
      {/* Header Controls */}
      <div className="flex flex-wrap items-center gap-3">
        <div className="glass-card rounded-xl border border-white/5 flex items-center gap-3 px-4 py-3 flex-1 min-w-64">
          <Brain size={16} className="text-indigo-400 flex-shrink-0" />
          <input
            value={target}
            onChange={e => setTarget(e.target.value)}
            className="bg-transparent text-sm text-slate-300 outline-none flex-1 font-mono placeholder-slate-600"
            placeholder="Target scope..."
          />
        </div>
        <button
          onClick={regenerate}
          disabled={regenerating}
          className="flex items-center gap-2 px-4 py-3 bg-gradient-to-r from-indigo-500 to-violet-600 text-white text-sm font-semibold rounded-xl hover:from-indigo-400 hover:to-violet-500 transition-all disabled:opacity-50"
        >
          <RefreshCw size={14} className={regenerating ? 'animate-spin' : ''} />
          {regenerating ? 'Regenerating...' : 'Regenerate AI Summaries'}
        </button>
      </div>

      {/* Security Posture Header */}
      <div className="glass-card rounded-2xl border border-indigo-500/20 p-6 relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-indigo-500/5 via-violet-500/5 to-transparent" />
        <div className="relative flex flex-wrap items-center gap-8">
          <div>
            <div className="text-xs text-slate-500 uppercase tracking-widest mb-1 flex items-center gap-2">
              <Zap size={11} className="text-indigo-400" />
              AI Security Intelligence Engine
            </div>
            <div className="text-lg font-bold text-white">Live Multi-Perspective LLM Synthesis</div>
            <p className="text-xs text-slate-400 mt-1 max-w-lg">Powered by backend GPT-4o neural reasoning across target network vectors.</p>
          </div>
        </div>
      </div>

      {/* Summary Cards Grid */}
      <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">
        <SummaryCard
          icon={<Building2 size={16} />}
          title="Executive Summary"
          subtitle="Board & CISO briefing"
          content={summaries?.executive_summary}
          accent="indigo"
        />
        <SummaryCard
          icon={<Terminal size={16} />}
          title="Technical Summary"
          subtitle="Engineering & SecOps deep dive"
          content={summaries?.technical_summary}
          accent="cyan"
        />
        <SummaryCard
          icon={<AlertTriangle size={16} />}
          title="SOC Analyst Alert"
          subtitle="Immediate triage & response actions"
          content={summaries?.soc_analyst_alert}
          accent="rose"
        />
        <SummaryCard
          icon={<Scale size={16} />}
          title="Compliance Summary"
          subtitle="ISO 27001, NIST, PCI-DSS mapping"
          content={summaries?.compliance_summary}
          accent="amber"
        />
      </div>
    </div>
  )
}
