import React, { useState } from 'react'
import { Code, Play, Send, CheckCircle2, Copy } from 'lucide-react'
import { apiClient } from '../api/client'

const ENDPOINTS = [
  { method: 'GET', path: '/connectors/health', label: 'Connector Health Status' },
  { method: 'GET', path: '/connectors/metrics', label: 'Connector Telemetry Metrics' },
  { method: 'GET', path: '/dashboard?target=192.168.1.0/24', label: 'Executive Dashboard Data' },
  { method: 'GET', path: '/assets?target=192.168.1.0/24', label: 'Master Asset Inventory' },
  { method: 'GET', path: '/topology?target=192.168.1.0/24', label: 'Network Topology Graph' },
  { method: 'GET', path: '/ai-summary?target=192.168.1.0/24', label: 'AI Intelligence Summaries' },
  { method: 'POST', path: '/connectors/refresh', label: 'Trigger Background Refresh' },
]

export default function DeveloperApiExplorerPage() {
  const [selectedEndpoint, setSelectedEndpoint] = useState(ENDPOINTS[0])
  const [responseJson, setResponseJson] = useState<string>('')
  const [loading, setLoading] = useState(false)
  const [copied, setCopied] = useState(false)

  const handleExecute = async () => {
    setLoading(true)
    try {
      if (selectedEndpoint.method === 'GET') {
        const res = await apiClient.get(selectedEndpoint.path)
        setResponseJson(JSON.stringify(res.data, null, 2))
      } else {
        const res = await apiClient.post(selectedEndpoint.path)
        setResponseJson(JSON.stringify(res.data, null, 2))
      }
    } catch (err: any) {
      setResponseJson(JSON.stringify(err.response?.data || { error: err.message }, null, 2))
    }
    setLoading(false)
  }

  const copyResponse = () => {
    navigator.clipboard.writeText(responseJson)
    setCopied(true)
    setTimeout(() => setCopied(false), 1500)
  }

  return (
    <div className="p-6 space-y-6">
      <div>
        <h2 className="text-base font-bold text-white flex items-center gap-2">
          <Code size={18} className="text-cyan-400" />
          Developer Interactive API Explorer
        </h2>
        <p className="text-xs text-slate-400">Test platform REST API endpoints directly against the FastAPI Gateway</p>
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        {/* Endpoints List */}
        <div className="glass-card rounded-xl border border-white/5 p-4 space-y-2">
          <div className="text-xs font-mono uppercase tracking-widest text-slate-500 mb-2">Available Endpoints</div>
          {ENDPOINTS.map((ep) => (
            <button
              key={ep.path}
              onClick={() => setSelectedEndpoint(ep)}
              className={`w-full flex items-center justify-between p-3 rounded-lg text-left transition-all ${
                selectedEndpoint.path === ep.path
                  ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/30'
                  : 'text-slate-300 hover:bg-white/5'
              }`}
            >
              <div>
                <div className="text-xs font-medium">{ep.label}</div>
                <div className="text-[10px] text-slate-500 font-mono">{ep.path}</div>
              </div>
              <span className={`text-[10px] font-mono font-bold px-2 py-0.5 rounded ${
                ep.method === 'GET' ? 'bg-emerald-500/20 text-emerald-400' : 'bg-indigo-500/20 text-indigo-400'
              }`}>
                {ep.method}
              </span>
            </button>
          ))}
        </div>

        {/* Execution Response Pane */}
        <div className="xl:col-span-2 glass-card rounded-xl border border-white/5 p-5 space-y-4">
          <div className="flex justify-between items-center border-b border-white/5 pb-3">
            <div>
              <span className="text-xs text-slate-400">Selected Endpoint: </span>
              <span className="text-xs font-mono font-bold text-cyan-400">{selectedEndpoint.method} {selectedEndpoint.path}</span>
            </div>
            <div className="flex gap-2">
              <button
                onClick={handleExecute}
                disabled={loading}
                className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-xs font-semibold rounded-lg hover:from-cyan-400 hover:to-indigo-500 transition-all"
              >
                <Send size={13} />
                {loading ? 'Sending...' : 'Send Request'}
              </button>
              {responseJson && (
                <button onClick={copyResponse} className="p-2 border border-slate-700 text-slate-400 hover:text-cyan-400 rounded-lg">
                  {copied ? <CheckCircle2 size={14} className="text-emerald-400" /> : <Copy size={14} />}
                </button>
              )}
            </div>
          </div>

          {/* Response Payload */}
          <div className="bg-slate-950 p-4 rounded-xl border border-slate-800 font-mono text-xs text-cyan-300 min-h-[300px] max-h-[450px] overflow-y-auto">
            {responseJson ? (
              <pre>{responseJson}</pre>
            ) : (
              <div className="text-slate-600 text-center py-24">
                Click "Send Request" to execute API call against backend
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
