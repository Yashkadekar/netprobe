import React, { useState, useEffect } from 'react'
import { Search, Globe, Shield, AlertTriangle, Download, Server, Cpu, CheckCircle2, Loader2, Network, Hash, MapPin, ServerOff } from 'lucide-react'
import { apiClient } from '../api/client'
import { IPProfile } from '../api/openapi_types'

export default function ASNIntelligencePage() {
  const [target, setTarget] = useState('8.8.8.8')
  const [profile, setProfile] = useState<IPProfile | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleLookup = async (lookupTarget?: string) => {
    const query = lookupTarget || target
    if (!query.trim()) return
    setLoading(true)
    setError(null)
    try {
      const res = await apiClient.get<IPProfile>(`/intelligence/asn?target=${encodeURIComponent(query.trim())}`)
      setProfile(res.data)
    } catch (err: any) {
      console.warn('[ASN INTEL] Lookup error:', err)
      setError(`Failed to retrieve live BGP ASN intelligence for target "${query}".`)
    }
    setLoading(false)
  }

  useEffect(() => {
    handleLookup('8.8.8.8')
  }, [])

  return (
    <div className="p-6 space-y-6">
      {/* Search Header */}
      <div className="glass-card rounded-2xl p-6 border border-white/5 space-y-4">
        <div>
          <h2 className="text-base font-bold text-white flex items-center gap-2">
            <Globe size={18} className="text-cyan-400" />
            Module 1: ASN & IP Intelligence Engine
          </h2>
          <p className="text-xs text-slate-400">Live BGP ASN resolution, WHOIS RDAP records, IPinfo geolocation, and AbuseIPDB reputation scoring</p>
        </div>

        <div className="flex gap-3">
          <div className="relative flex-1">
            <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" />
            <input
              type="text"
              value={target}
              onChange={e => setTarget(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && handleLookup()}
              placeholder="Enter IP (e.g. 8.8.8.8, 1.1.1.1, 104.247.81.99) or ASN (e.g. AS15169)..."
              className="w-full pl-9 pr-4 py-2.5 bg-slate-900 border border-slate-700 rounded-xl text-xs text-slate-200 focus:outline-none focus:border-cyan-500 font-mono"
            />
          </div>
          <button
            onClick={() => handleLookup()}
            disabled={loading}
            className="flex items-center gap-2 px-5 py-2.5 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white text-xs font-semibold rounded-xl hover:from-cyan-400 hover:to-indigo-500 transition-all shadow-lg shadow-cyan-500/20 disabled:opacity-50"
          >
            {loading ? <Loader2 size={14} className="animate-spin" /> : <Search size={14} />}
            {loading ? 'Resolving Live Connectors...' : 'Lookup Intelligence'}
          </button>
        </div>

        {/* Quick IP Presets */}
        <div className="flex items-center gap-2 text-xs">
          <span className="text-slate-500 font-mono text-[11px]">Quick Tests:</span>
          {['8.8.8.8', '1.1.1.1', '104.247.81.99', '142.251.223.238'].map(ip => (
            <button
              key={ip}
              onClick={() => { setTarget(ip); handleLookup(ip) }}
              className="px-2.5 py-1 bg-slate-800 hover:bg-cyan-500/20 hover:text-cyan-400 text-slate-400 border border-slate-700 rounded-lg font-mono text-[11px] transition-all"
            >
              {ip}
            </button>
          ))}
        </div>
      </div>

      {error && (
        <div className="p-4 bg-rose-500/10 border border-rose-500/30 rounded-xl text-xs text-rose-400 flex items-center gap-2">
          <AlertTriangle size={14} /> {error}
        </div>
      )}

      {/* Results View */}
      {profile && (
        <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
          {/* Network Identity */}
          <div className="glass-card rounded-xl border border-white/5 p-5 space-y-4">
            <div className="text-xs font-mono text-cyan-400 uppercase tracking-widest flex items-center gap-2">
              <Hash size={14} /> Network Identity & WHOIS
            </div>
            <div className="space-y-2.5 text-xs">
              {[
                ['IP Target', profile.ip],
                ['ASN Number', profile.asn || 'Unknown'],
                ['Organization', profile.organization || 'Unknown Organization'],
                ['Country / City', `${profile.country || 'Unknown'} / ${profile.city || 'Unknown'}`],
                ['Hostname', profile.hostname || 'Unknown'],
                ['Connector Source', profile.source || 'IPinfo / RDAP Connectors'],
              ].map(([k, v]) => (
                <div key={k} className="flex justify-between gap-4 border-b border-white/3 pb-1.5">
                  <span className="text-slate-500">{k}</span>
                  <span className="text-slate-200 font-mono font-medium text-right truncate">{v}</span>
                </div>
              ))}
            </div>
          </div>

          {/* AbuseIPDB Reputation */}
          <div className="glass-card rounded-xl border border-white/5 p-5 space-y-4">
            <div className="text-xs font-mono text-amber-400 uppercase tracking-widest flex items-center gap-2">
              <Shield size={14} /> AbuseIPDB Reputation Scoring
            </div>
            <div className="flex items-center gap-4">
              <div className={`text-4xl font-bold font-mono ${
                (profile.abuse_confidence_score || 0) === 0 ? 'text-emerald-400' :
                (profile.abuse_confidence_score || 0) < 30 ? 'text-amber-400' : 'text-rose-400'
              }`}>
                {profile.abuse_confidence_score ?? 0}%
              </div>
              <div>
                <div className="text-xs text-slate-200 font-semibold">Abuse Confidence Score</div>
                <div className="text-[11px] text-slate-400 mt-0.5">{profile.total_abuse_reports ?? 0} total malicious reports registered</div>
              </div>
            </div>
            <div className="p-3 bg-slate-900/60 border border-slate-800 rounded-lg text-xs text-slate-400">
              {(profile.abuse_confidence_score || 0) === 0 ? (
                <span className="text-emerald-400 flex items-center gap-1.5"><CheckCircle2 size={12} /> Clean IP reputation. Zero abuse reports registered.</span>
              ) : (
                <span className="text-amber-400 flex items-center gap-1.5"><AlertTriangle size={12} /> Warning: Elevated abuse reports recorded by community sensors.</span>
              )}
            </div>
          </div>

          {/* Allocated BGP Prefixes */}
          <div className="glass-card rounded-xl border border-white/5 p-5 space-y-4">
            <div className="text-xs font-mono text-indigo-400 uppercase tracking-widest flex items-center gap-2">
              <Network size={14} /> BGP View Advertised Prefixes
            </div>
            {(profile.allocated_prefixes && profile.allocated_prefixes.length > 0) ? (
              <div className="flex flex-wrap gap-1.5">
                {profile.allocated_prefixes.map(p => (
                  <span key={p} className="px-2.5 py-1 bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 rounded-lg font-mono text-xs font-semibold">
                    {p}
                  </span>
                ))}
              </div>
            ) : (
              <div className="text-xs text-slate-500 py-6 text-center">No allocated BGP prefixes returned for target</div>
            )}
          </div>
        </div>
      )}
    </div>
  )
}
