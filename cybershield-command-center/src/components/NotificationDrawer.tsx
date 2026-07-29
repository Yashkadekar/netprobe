import React from 'react'
import { X, Bell, Shield, AlertTriangle, CheckCircle2, Trash2 } from 'lucide-react'
import { useNotificationStore } from '../store/notification_store'

interface NotificationDrawerProps {
  isOpen: boolean
  onClose: () => void
}

export default function NotificationDrawer({ isOpen, onClose }: NotificationDrawerProps) {
  const { notifications, markAllRead, clearAll } = useNotificationStore()

  if (!isOpen) return null

  const getSeverityBadge = (severity: string) => {
    switch (severity) {
      case 'CRITICAL': return <span className="px-2 py-0.5 bg-rose-500/10 text-rose-400 border border-rose-500/20 rounded text-[9px] font-bold">CRITICAL</span>
      case 'WARNING': return <span className="px-2 py-0.5 bg-amber-500/10 text-amber-400 border border-amber-500/20 rounded text-[9px] font-bold">WARNING</span>
      default: return <span className="px-2 py-0.5 bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 rounded text-[9px] font-bold">INFO</span>
    }
  }

  return (
    <div className="fixed inset-0 z-50 overflow-hidden bg-black/40 backdrop-blur-xs animate-in fade-in duration-200">
      <div className="absolute inset-y-0 right-0 max-w-full flex pl-10">
        <div className="w-96 glass-panel border-l border-cyber-border flex flex-col shadow-2xl">
          {/* Drawer Header */}
          <div className="flex items-center justify-between p-4 border-b border-cyber-border">
            <div className="flex items-center gap-2">
              <Bell size={18} className="text-cyan-400" />
              <h2 className="text-sm font-semibold text-white">System Audit & Live Alerts</h2>
            </div>
            <div className="flex items-center gap-1">
              <button onClick={clearAll} title="Clear All" className="p-1.5 text-slate-500 hover:text-rose-400 hover:bg-rose-500/10 rounded-lg transition-colors">
                <Trash2 size={14} />
              </button>
              <button onClick={onClose} className="p-1.5 text-slate-500 hover:text-slate-300 hover:bg-white/5 rounded-lg transition-colors">
                <X size={16} />
              </button>
            </div>
          </div>

          {/* Actions Bar */}
          <div className="px-4 py-2 bg-slate-950/40 border-b border-cyber-border flex justify-between items-center text-xs">
            <span className="text-slate-500 font-mono">{notifications.length} audit events</span>
            <button onClick={markAllRead} className="text-cyan-400 hover:underline text-[11px]">Mark all as read</button>
          </div>

          {/* Event Stream */}
          <div className="flex-1 overflow-y-auto p-4 space-y-3">
            {notifications.length === 0 ? (
              <div className="py-20 text-center text-slate-600 text-xs flex flex-col items-center gap-2">
                <Shield size={28} className="opacity-30" />
                <span>No audit events or system notifications</span>
              </div>
            ) : (
              notifications.map((evt) => (
                <div key={evt.id} className="p-3 glass-card rounded-xl border border-white/5 space-y-1.5">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold text-slate-200">{evt.action}</span>
                    {getSeverityBadge(evt.severity)}
                  </div>
                  <p className="text-xs text-slate-400 leading-relaxed">{evt.details}</p>
                  <div className="flex justify-between items-center text-[10px] text-slate-600 pt-1 font-mono">
                    <span>{evt.actor}</span>
                    <span>{evt.timestamp.substring(11, 19)}</span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
