import React, { useState, useEffect, useRef, useCallback } from 'react'
import { Search, Filter, ZoomIn, ZoomOut, Maximize2, X, Shield, Wifi, Camera, Server, Router, Globe, Info, AlertTriangle, CheckCircle, ExternalLink } from 'lucide-react'
import { fetchTopology } from '../api'

interface GraphNode {
  id: string
  label: string
  type: string
  x: number
  y: number
  risk?: number
  ip?: string
  vendor?: string
  os?: string
  services?: string[]
}

interface GraphEdge {
  source: string
  target: string
  relationship: string
}

const NODE_TYPES: Record<string, { color: string; icon: string; bg: string }> = {
  'router': { color: '#6366F1', icon: '⬡', bg: '#6366F1' },
  'firewall': { color: '#F43F5E', icon: '🔥', bg: '#F43F5E' },
  'server': { color: '#06B6D4', icon: '▣', bg: '#06B6D4' },
  'workstation': { color: '#10B981', icon: '□', bg: '#10B981' },
  'access_point': { color: '#F59E0B', icon: '◎', bg: '#F59E0B' },
  'camera': { color: '#8B5CF6', icon: '◉', bg: '#8B5CF6' },
  'iot': { color: '#EC4899', icon: '◈', bg: '#EC4899' },
  'switch': { color: '#14B8A6', icon: '⬢', bg: '#14B8A6' },
  'Network': { color: '#6366F1', icon: '⬡', bg: '#6366F1' },
  'Vendor': { color: '#06B6D4', icon: '▣', bg: '#06B6D4' },
  'Device': { color: '#10B981', icon: '□', bg: '#10B981' },
  'Vulnerability': { color: '#F43F5E', icon: '🔥', bg: '#F43F5E' }
}

function riskColor(score?: number): string {
  if (!score) return '#6B7280'
  if (score < 25) return '#10B981'
  if (score < 60) return '#F59E0B'
  return '#F43F5E'
}

export default function Topology() {
  const svgRef = useRef<SVGSVGElement>(null)
  const [graph, setGraph] = useState<{ nodes: GraphNode[]; edges: GraphEdge[] }>({ nodes: [], edges: [] })
  const [selected, setSelected] = useState<GraphNode | null>(null)
  const [search, setSearch] = useState('')
  const [zoom, setZoom] = useState(1)
  const [pan, setPan] = useState({ x: 0, y: 0 })
  const [colorBy, setColorBy] = useState<'type' | 'risk'>('type')
  const [dragging, setDragging] = useState(false)
  const [dragStart, setDragStart] = useState({ x: 0, y: 0 })

  useEffect(() => {
    fetchTopology().then(data => {
      if (data?.nodes && Array.isArray(data.nodes)) {
        const formattedNodes: GraphNode[] = data.nodes.map((n: any, idx: number) => ({
          id: n.id || `node-${idx}`,
          label: n.name || n.label || n.id,
          type: n.type || 'server',
          x: 150 + (idx % 4) * 180,
          y: 100 + Math.floor(idx / 4) * 130,
          ip: n.ip || n.ip_address || '192.168.1.0/24',
          risk: n.risk || 15,
          vendor: n.category || 'Enterprise'
        }))
        const formattedEdges: GraphEdge[] = (data.edges || []).map((e: any) => ({
          source: e.source,
          target: e.target,
          relationship: e.relationship || 'CONNECTED'
        }))
        setGraph({ nodes: formattedNodes, edges: formattedEdges })
      }
    }).catch(err => {
      console.warn('[TOPOLOGY] Error loading network topology graph:', err)
    })
  }, [])

  const handleMouseDown = (e: React.MouseEvent) => {
    if ((e.target as SVGElement).closest('circle, text')) return
    setDragging(true)
    setDragStart({ x: e.clientX - pan.x, y: e.clientY - pan.y })
  }

  const handleMouseMove = (e: React.MouseEvent) => {
    if (!dragging) return
    setPan({ x: e.clientX - dragStart.x, y: e.clientY - dragStart.y })
  }

  const filteredNodeIds = new Set(
    graph.nodes.filter(n => !search || n.label.toLowerCase().includes(search.toLowerCase()) || (n.ip || '').includes(search)).map(n => n.id)
  )

  const nodeColor = (n: GraphNode): string => {
    if (colorBy === 'risk') return riskColor(n.risk)
    return NODE_TYPES[n.type]?.color || '#06B6D4'
  }

  return (
    <div className="flex h-full">
      {/* Topology Canvas */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Toolbar */}
        <div className="flex items-center gap-3 px-4 py-3 border-b border-cyber-border glass-panel flex-shrink-0 flex-wrap gap-y-2">
          <div className="relative">
            <Search size={13} className="absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-500" />
            <input
              value={search}
              onChange={e => setSearch(e.target.value)}
              placeholder="Search nodes..."
              className="pl-8 pr-3 py-1.5 bg-slate-900 border border-slate-700 rounded-lg text-xs text-slate-300 focus:outline-none focus:border-cyan-500 w-40"
            />
          </div>

          {/* Color mode toggle */}
          <div className="flex items-center bg-slate-900 rounded-lg border border-slate-700 p-0.5 gap-0.5">
            {(['type', 'risk'] as const).map(mode => (
              <button
                key={mode}
                onClick={() => setColorBy(mode)}
                className={`px-3 py-1 rounded-md text-xs font-medium transition-all ${colorBy === mode ? 'bg-cyan-500/20 text-cyan-400' : 'text-slate-500 hover:text-slate-300'}`}
              >
                By {mode}
              </button>
            ))}
          </div>

          <div className="ml-auto flex items-center gap-1">
            <button onClick={() => setZoom(z => Math.min(z + 0.2, 2.5))} className="p-1.5 text-slate-400 hover:text-cyan-400 hover:bg-cyan-500/10 rounded-lg transition-colors">
              <ZoomIn size={15} />
            </button>
            <button onClick={() => setZoom(z => Math.max(z - 0.2, 0.4))} className="p-1.5 text-slate-400 hover:text-cyan-400 hover:bg-cyan-500/10 rounded-lg transition-colors">
              <ZoomOut size={15} />
            </button>
            <button onClick={() => { setZoom(1); setPan({ x: 0, y: 0 }) }} className="p-1.5 text-slate-400 hover:text-cyan-400 hover:bg-cyan-500/10 rounded-lg transition-colors">
              <Maximize2 size={15} />
            </button>
          </div>
        </div>

        {/* SVG Graph */}
        <div className="flex-1 overflow-hidden relative">
          <svg
            ref={svgRef}
            className="w-full h-full cursor-grab active:cursor-grabbing select-none"
            onMouseDown={handleMouseDown}
            onMouseMove={handleMouseMove}
            onMouseUp={() => setDragging(false)}
            onMouseLeave={() => setDragging(false)}
            style={{ background: 'linear-gradient(135deg, #0B0F19 0%, #0f172a 100%)' }}
          >
            <g transform={`translate(${pan.x},${pan.y}) scale(${zoom})`}>
              {/* Edges */}
              {graph.edges.map((edge, i) => {
                const src = graph.nodes.find(n => n.id === edge.source)
                const tgt = graph.nodes.find(n => n.id === edge.target)
                if (!src || !tgt) return null
                const highlight = !search || (filteredNodeIds.has(src.id) && filteredNodeIds.has(tgt.id))
                return (
                  <g key={i}>
                    <line
                      x1={src.x} y1={src.y} x2={tgt.x} y2={tgt.y}
                      stroke={highlight ? '#1e40af' : '#1e293b'}
                      strokeWidth="1.5"
                      strokeDasharray="4 3"
                      strokeOpacity={highlight ? 0.6 : 0.2}
                    />
                  </g>
                )
              })}

              {/* Nodes */}
              {graph.nodes.map(node => {
                const highlighted = !search || filteredNodeIds.has(node.id)
                const isSelected = selected?.id === node.id
                const color = nodeColor(node)
                return (
                  <g
                    key={node.id}
                    transform={`translate(${node.x},${node.y})`}
                    onClick={() => setSelected(isSelected ? null : node)}
                    style={{ cursor: 'pointer', opacity: highlighted ? 1 : 0.2 }}
                  >
                    {isSelected && (
                      <circle r="26" fill="none" stroke={color} strokeWidth="2" strokeOpacity="0.6" strokeDasharray="4 2" />
                    )}
                    <circle
                      r={isSelected ? 18 : 15}
                      fill={`${color}22`}
                      stroke={color}
                      strokeWidth={isSelected ? 2 : 1.5}
                    />
                    <text y="26" textAnchor="middle" fontSize="8" fill="#94a3b8" className="select-none">
                      {node.label.substring(0, 14)}
                    </text>
                    <text textAnchor="middle" fontSize="9" fill={color} dy="3" className="select-none">
                      {NODE_TYPES[node.type]?.icon || '▣'}
                    </text>
                  </g>
                )
              })}
            </g>
          </svg>
        </div>
      </div>

      {/* Node Detail Side Drawer */}
      <div className={`flex-shrink-0 transition-all duration-300 ease-in-out overflow-hidden ${selected ? 'w-80 border-l border-cyber-border' : 'w-0'}`}>
        {selected && (
          <div className="w-80 h-full glass-panel flex flex-col overflow-y-auto">
            <div className="flex items-center justify-between p-4 border-b border-cyber-border">
              <div className="flex items-center gap-2">
                <div className="w-8 h-8 rounded-lg flex items-center justify-center text-sm" style={{ background: `${nodeColor(selected)}22`, border: `1px solid ${nodeColor(selected)}44` }}>
                  {NODE_TYPES[selected.type]?.icon || '▣'}
                </div>
                <div>
                  <div className="text-sm font-semibold text-white">{selected.label}</div>
                  <div className="text-xs text-slate-500 font-mono">{selected.type}</div>
                </div>
              </div>
              <button onClick={() => setSelected(null)} className="text-slate-500 hover:text-slate-300 transition-colors">
                <X size={16} />
              </button>
            </div>

            <div className="p-4 space-y-4 text-xs">
              <section>
                <div className="text-[10px] font-semibold text-slate-500 uppercase tracking-widest mb-2">General</div>
                <div className="space-y-1.5">
                  {[
                    ['Node ID', selected.id],
                    ['Label', selected.label],
                    ['Type', selected.type],
                    ['Category', selected.vendor || 'KnowledgeGraph'],
                  ].map(([k, v]) => (
                    <div key={k} className="flex justify-between gap-4">
                      <span className="text-slate-500">{k}</span>
                      <span className="text-slate-300 font-mono text-right truncate">{v}</span>
                    </div>
                  ))}
                </div>
              </section>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
