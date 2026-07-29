import React, { useEffect, useState } from 'react'
import { Search, Filter, Download, ChevronUp, ChevronDown, SlidersHorizontal, Camera, Wifi, Server, Monitor, Shield, AlertTriangle, CheckCircle2 } from 'lucide-react'
import { fetchAssets } from '../api'

interface Asset {
  device_id: string
  ip_address: string
  hostname?: string
  device_type: string
  operating_system: string
  vendor: string
  network: string
  services: Array<{ port: number; service_name: string }>
  risk?: number
  last_updated: string
}

type SortKey = keyof Asset | 'risk'

function DeviceIcon({ type }: { type: string }) {
  if (type.includes('Camera') || type.includes('NVR')) return <Camera size={14} className="text-violet-400" />
  if (type.includes('Wireless') || type.includes('AP')) return <Wifi size={14} className="text-amber-400" />
  if (type.includes('Firewall')) return <Shield size={14} className="text-rose-400" />
  if (type.includes('Workstation')) return <Monitor size={14} className="text-emerald-400" />
  return <Server size={14} className="text-cyan-400" />
}

function RiskBadge({ score }: { score?: number }) {
  if (!score) return <span className="text-slate-600 text-[10px]">N/A</span>
  const [bg, text, label] = score < 25 ? ['bg-emerald-500/10', 'text-emerald-400', 'LOW'] : score < 60 ? ['bg-amber-500/10', 'text-amber-400', 'MED'] : ['bg-rose-500/10', 'text-rose-400', 'HIGH']
  return (
    <div className="flex items-center gap-1.5">
      <span className={`font-mono font-bold text-sm ${text}`}>{score}</span>
      <span className={`text-[9px] font-semibold px-1.5 py-0.5 rounded ${bg} ${text} border border-current border-opacity-20`}>{label}</span>
    </div>
  )
}

export default function AssetInventory() {
  const [assets, setAssets] = useState<Asset[]>([])
  const [search, setSearch] = useState('')
  const [sortKey, setSortKey] = useState<SortKey>('risk')
  const [sortDir, setSortDir] = useState<'asc' | 'desc'>('desc')
  const [typeFilter, setTypeFilter] = useState('All')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchAssets().then(data => { if (Array.isArray(data)) setAssets(data); setLoading(false) }).catch(() => setLoading(false))
  }, [])

  const deviceTypes = ['All', ...Array.from(new Set(assets.map(a => a.device_type)))]

  const filtered = assets
    .filter(a => {
      const q = search.toLowerCase()
      return (typeFilter === 'All' || a.device_type === typeFilter) &&
        (!q || a.ip_address.includes(q) || (a.hostname || '').toLowerCase().includes(q) || a.device_type.toLowerCase().includes(q) || a.vendor.toLowerCase().includes(q))
    })
    .sort((a, b) => {
      const av = sortKey === 'risk' ? (a.risk || 0) : (a as any)[sortKey] || ''
      const bv = sortKey === 'risk' ? (b.risk || 0) : (b as any)[sortKey] || ''
      return sortDir === 'asc' ? (av > bv ? 1 : -1) : (av < bv ? 1 : -1)
    })

  const handleSort = (key: SortKey) => {
    if (sortKey === key) setSortDir(d => d === 'asc' ? 'desc' : 'asc')
    else { setSortKey(key); setSortDir('desc') }
  }

  const downloadCSV = () => {
    const header = 'Device ID,IP Address,Hostname,Device Type,OS,Vendor,Network,Risk Score,Last Updated\n'
    const rows = filtered.map(a => `${a.device_id},${a.ip_address},${a.hostname || ''},${a.device_type},${a.operating_system},${a.vendor},${a.network},${a.risk || ''},${a.last_updated}`).join('\n')
    const blob = new Blob([header + rows], { type: 'text/csv' })
    const url = URL.createObjectURL(blob)
    const el = document.createElement('a'); el.href = url; el.download = 'cybershield-asset-inventory.csv'; el.click()
  }

  const SortIcon = ({ col }: { col: SortKey }) => sortKey !== col ? null : sortDir === 'asc' ? <ChevronUp size={12} /> : <ChevronDown size={12} />

  return (
    <div className="p-6 space-y-5">
      {/* Header Controls */}
      <div className="flex flex-wrap items-center gap-3">
        <div className="relative flex-1 min-w-48">
          <Search size={13} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" />
          <input
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Search by IP, hostname, vendor, type..."
            className="w-full pl-9 pr-4 py-2.5 bg-slate-900 border border-slate-700 rounded-xl text-sm text-slate-300 placeholder-slate-600 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500/20 transition-all"
          />
        </div>

        <div className="flex items-center gap-1 bg-slate-900 border border-slate-700 rounded-xl p-1 flex-wrap">
          {deviceTypes.slice(0, 6).map(type => (
            <button key={type} onClick={() => setTypeFilter(type)} className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${typeFilter === type ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/30' : 'text-slate-500 hover:text-slate-300'}`}>
              {type}
            </button>
          ))}
        </div>

        <button onClick={downloadCSV} className="flex items-center gap-2 px-4 py-2.5 border border-slate-700 text-slate-400 text-sm rounded-xl hover:border-cyan-500/40 hover:text-cyan-400 transition-all">
          <Download size={14} />
          Export CSV
        </button>
      </div>

      {/* Stats */}
      <div className="flex items-center gap-4 text-xs text-slate-500">
        <span><span className="text-slate-300 font-semibold">{filtered.length}</span> assets shown</span>
        <span className="text-slate-700">|</span>
        <span className="text-rose-400 font-medium">{filtered.filter(a => (a.risk || 0) >= 60).length} HIGH risk</span>
        <span className="text-amber-400 font-medium">{filtered.filter(a => (a.risk || 0) >= 25 && (a.risk || 0) < 60).length} MEDIUM</span>
        <span className="text-emerald-400 font-medium">{filtered.filter(a => (a.risk || 0) < 25).length} LOW</span>
      </div>

      {/* Table */}
      <div className="glass-card rounded-xl border border-white/5 overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-xs">
            <thead>
              <tr className="border-b border-white/5 text-slate-500">
                {[
                  { key: 'device_type' as SortKey, label: 'Device' },
                  { key: 'ip_address' as SortKey, label: 'IP Address' },
                  { key: 'vendor' as SortKey, label: 'Vendor' },
                  { key: 'operating_system' as SortKey, label: 'OS' },
                  { key: 'network' as SortKey, label: 'Network' },
                  { key: 'services' as SortKey, label: 'Services' },
                  { key: 'risk' as SortKey, label: 'Risk Score' },
                  { key: 'last_updated' as SortKey, label: 'Last Seen' },
                ].map(col => (
                  <th key={col.key} className="px-4 py-3 text-left font-medium">
                    <button onClick={() => handleSort(col.key)} className="flex items-center gap-1 hover:text-slate-300 transition-colors">
                      {col.label} <SortIcon col={col.key} />
                    </button>
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {filtered.map((asset, i) => (
                <tr key={asset.device_id} className="border-b border-white/3 hover:bg-white/3 transition-colors">
                  <td className="px-4 py-3">
                    <div className="flex items-center gap-2">
                      <DeviceIcon type={asset.device_type} />
                      <span className="text-slate-300 font-medium">{asset.device_type}</span>
                    </div>
                    {asset.hostname && <div className="text-slate-600 font-mono text-[10px] mt-0.5 ml-5">{asset.hostname}</div>}
                  </td>
                  <td className="px-4 py-3 font-mono text-cyan-400">{asset.ip_address}</td>
                  <td className="px-4 py-3 text-slate-400">{asset.vendor}</td>
                  <td className="px-4 py-3 text-slate-500">{asset.operating_system}</td>
                  <td className="px-4 py-3 text-slate-500 max-w-[120px] truncate">{asset.network}</td>
                  <td className="px-4 py-3">
                    <div className="flex flex-wrap gap-1">
                      {asset.services.slice(0, 2).map(svc => (
                        <span key={svc.port} className="px-1.5 py-0.5 bg-slate-800 text-slate-400 rounded font-mono text-[9px]">{svc.port}</span>
                      ))}
                      {asset.services.length > 2 && <span className="text-slate-600 text-[9px]">+{asset.services.length - 2}</span>}
                    </div>
                  </td>
                  <td className="px-4 py-3"><RiskBadge score={asset.risk} /></td>
                  <td className="px-4 py-3 text-slate-600">{asset.last_updated}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {filtered.length === 0 && (
          <div className="text-center py-16 text-slate-600">
            <Server size={32} className="mx-auto mb-3 opacity-30" />
            No assets match your current filters
          </div>
        )}
      </div>
    </div>
  )
}
