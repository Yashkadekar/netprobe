import React, { useState, useEffect } from 'react'
import { Search, Command, Server, Globe, Shield, FileText, X, AlertTriangle, ArrowRight, Zap } from 'lucide-react'

interface CommandPaletteProps {
  isOpen: boolean
  onClose: () => void
  onNavigate: (path: string) => void
}

const COMMAND_ITEMS = [
  { id: 'nav-dashboard', title: 'Executive Dashboard', category: 'Navigation', icon: <Globe size={14} />, path: '/' },
  { id: 'nav-asn', title: 'Module 1: ASN & IP Intelligence', category: 'Navigation', icon: <Globe size={14} />, path: '/asn' },
  { id: 'nav-discovery', title: 'Module 2: Network Discovery Scan', category: 'Navigation', icon: <Search size={14} />, path: '/discovery' },
  { id: 'nav-assets', title: 'Module 3: Asset Inventory', category: 'Navigation', icon: <Server size={14} />, path: '/assets' },
  { id: 'nav-surveillance', title: 'Module 4: Surveillance & IoT Inventory', category: 'Navigation', icon: <Shield size={14} />, path: '/surveillance' },
  { id: 'nav-wireless', title: 'Module 5: Wireless Assessment', category: 'Navigation', icon: <Shield size={14} />, path: '/wireless' },
  { id: 'nav-ai', title: 'Module 6: AI Intelligence Engine', category: 'Navigation', icon: <Zap size={14} />, path: '/ai-summary' },
  { id: 'nav-reports', title: 'Module 7: Multi-Format Reports', category: 'Navigation', icon: <FileText size={14} />, path: '/reports' },
  { id: 'nav-connectors', title: 'Connector Health Status', category: 'System', icon: <Shield size={14} />, path: '/connectors/health' },
  { id: 'nav-metrics', title: 'Connector Telemetry Metrics', category: 'System', icon: <Shield size={14} />, path: '/connectors/metrics' },
  { id: 'nav-jobs', title: 'Job Center', category: 'System', icon: <Server size={14} />, path: '/jobs' },
  { id: 'nav-explorer', title: 'Developer API Explorer', category: 'System', icon: <FileText size={14} />, path: '/developer/api-explorer' },
  { id: 'nav-settings', title: 'System Settings', category: 'System', icon: <Command size={14} />, path: '/settings' },
]

export default function CommandPalette({ isOpen, onClose, onNavigate }: CommandPaletteProps) {
  const [query, setQuery] = useState('')

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        if (isOpen) onClose()
        else setQuery('')
      }
      if (e.key === 'Escape' && isOpen) {
        onClose()
      }
    }
    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [isOpen, onClose])

  if (!isOpen) return null

  const filtered = COMMAND_ITEMS.filter(item =>
    item.title.toLowerCase().includes(query.toLowerCase()) || item.category.toLowerCase().includes(query.toLowerCase())
  )

  const handleSelect = (path: string) => {
    onNavigate(path)
    onClose()
  }

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-24 bg-black/60 backdrop-blur-sm p-4 animate-in fade-in duration-200">
      <div className="w-full max-w-xl glass-card rounded-2xl border border-cyan-500/30 overflow-hidden shadow-2xl glow-cyan">
        {/* Search Header */}
        <div className="flex items-center px-4 py-3.5 border-b border-cyber-border gap-3 bg-slate-900/90">
          <Search size={18} className="text-cyan-400" />
          <input
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search assets, IPs, ASNs, reports, endpoints (Ctrl + K)..."
            className="w-full bg-transparent text-sm text-slate-100 placeholder-slate-500 focus:outline-none"
            autoFocus
          />
          <button onClick={onClose} className="p-1 rounded-lg text-slate-500 hover:text-slate-300 hover:bg-white/5">
            <X size={16} />
          </button>
        </div>

        {/* Results */}
        <div className="max-h-80 overflow-y-auto p-2 space-y-1">
          {filtered.length === 0 ? (
            <div className="py-12 text-center text-xs text-slate-500">
              No matching assets or endpoints found for "{query}"
            </div>
          ) : (
            filtered.map((item) => (
              <button
                key={item.id}
                onClick={() => handleSelect(item.path)}
                className="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-left hover:bg-cyan-500/10 text-slate-300 hover:text-cyan-400 group transition-all"
              >
                <div className="flex items-center gap-3">
                  <span className="p-1.5 rounded-lg bg-slate-800 text-slate-400 group-hover:text-cyan-400 group-hover:bg-cyan-500/20">
                    {item.icon}
                  </span>
                  <div>
                    <div className="text-xs font-semibold">{item.title}</div>
                    <div className="text-[10px] text-slate-500">{item.category}</div>
                  </div>
                </div>
                <ArrowRight size={14} className="opacity-0 group-hover:opacity-100 text-cyan-400 transition-opacity" />
              </button>
            ))
          )}
        </div>

        {/* Footer */}
        <div className="px-4 py-2 border-t border-cyber-border bg-slate-950/60 flex items-center justify-between text-[10px] text-slate-500">
          <span>Navigate with <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700">↑</kbd> <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700">↓</kbd></span>
          <span>Open <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700">↵</kbd></span>
          <span>Close <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700">ESC</kbd></span>
        </div>
      </div>
    </div>
  )
}
