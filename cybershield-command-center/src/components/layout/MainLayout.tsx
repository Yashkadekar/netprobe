import React, { useState, useEffect } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import {
  Shield, LayoutDashboard, Scan, Network, Server, AlertTriangle, FileText, Brain, ChevronRight,
  Menu, X, Activity, Bell, Settings, LogOut, Wifi, Camera, Sun, Moon, Search, Cpu, Users, Code, Clock
} from 'lucide-react'
import { useAuthStore } from '../../store/auth_store'
import { useThemeStore } from '../../store/theme_store'
import { useNotificationStore } from '../../store/notification_store'
import CommandPalette from '../CommandPalette'
import NotificationDrawer from '../NotificationDrawer'
import { ErrorBoundary } from '../ErrorBoundary'

interface NavItem {
  path: string
  label: string
  icon: React.ReactNode
  badge?: number
  roleRequired?: 'ADMIN' | 'ANALYST' | 'VIEWER'
}

const NAV_ITEMS: NavItem[] = [
  { path: '/', label: 'Executive Dashboard', icon: <LayoutDashboard size={18} /> },
  { path: '/asn', label: 'ASN & IP Intelligence', icon: <GlobeIcon size={18} /> },
  { path: '/discovery', label: 'Network Discovery Scan', icon: <Scan size={18} /> },
  { path: '/assets', label: 'Asset Inventory', icon: <Server size={18} /> },
  { path: '/surveillance', label: 'Surveillance & IoT', icon: <Camera size={18} /> },
  { path: '/wireless', label: 'Wireless Assessment', icon: <Wifi size={18} /> },
  { path: '/ai-summary', label: 'AI Intelligence Engine', icon: <Brain size={18} /> },
  { path: '/reports', label: 'Multi-Format Reports', icon: <FileText size={18} /> },
  { path: '/connectors/health', label: 'Connector Health', icon: <Activity size={18} /> },
  { path: '/connectors/metrics', label: 'Connector Metrics', icon: <Cpu size={18} /> },
  { path: '/jobs', label: 'Job Center', icon: <Clock size={18} /> },
  { path: '/developer/api-explorer', label: 'API Explorer', icon: <Code size={18} /> },
  { path: '/users', label: 'User Access Control', icon: <Users size={18} />, roleRequired: 'ADMIN' },
  { path: '/settings', label: 'Platform Settings', icon: <Settings size={18} /> },
]

function GlobeIcon({ size }: { size: number }) {
  return <Network size={size} />
}

export default function MainLayout({ children }: { children: React.ReactNode }) {
  const location = useLocation()
  const navigate = useNavigate()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [commandOpen, setCommandOpen] = useState(false)
  const [notifOpen, setNotifOpen] = useState(false)
  const [currentTime, setCurrentTime] = useState(new Date())

  const { user, logout, hasPermission } = useAuthStore()
  const { theme, setTheme } = useThemeStore()
  const { unreadCount } = useNotificationStore()

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000)
    return () => clearInterval(timer)
  }, [])

  const currentNav = NAV_ITEMS.find(n => n.path === location.pathname)

  return (
    <div className={`flex h-screen overflow-hidden ${theme === 'light' ? 'bg-slate-100 text-slate-900' : 'bg-[#0B0F19] text-slate-100'}`}>
      {/* Sidebar */}
      <aside className={`flex flex-col transition-all duration-300 ease-in-out ${sidebarOpen ? 'w-64' : 'w-16'} glass-panel border-r border-cyber-border flex-shrink-0 z-20`}>
        {/* Brand Header */}
        <div className="flex items-center gap-3 px-4 py-4 border-b border-cyber-border">
          <div className="relative flex-shrink-0">
            <div className="w-9 h-9 rounded-lg bg-gradient-to-br from-cyan-500 to-indigo-600 flex items-center justify-center glow-cyan">
              <Shield size={20} className="text-white" />
            </div>
            <span className="absolute -bottom-1 -right-1 w-3 h-3 bg-emerald-500 rounded-full border-2 border-[#0B0F19]" />
          </div>
          {sidebarOpen && (
            <div className="overflow-hidden">
              <p className="text-sm font-bold text-white leading-tight">CyberShield AI</p>
              <p className="text-xs text-cyan-400 font-medium">Command Center v2.0</p>
            </div>
          )}
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="ml-auto text-slate-400 hover:text-cyan-400 transition-colors flex-shrink-0"
          >
            {sidebarOpen ? <X size={16} /> : <Menu size={16} />}
          </button>
        </div>

        {/* Systems Operational Badge */}
        {sidebarOpen && (
          <div className="mx-3 mt-3 mb-1 px-3 py-2 rounded-lg bg-emerald-500/10 border border-emerald-500/20">
            <div className="flex items-center gap-2">
              <Activity size={12} className="text-emerald-400 animate-pulse" />
              <span className="text-xs text-emerald-400 font-medium">Engine v2.0 Operational</span>
            </div>
          </div>
        )}

        {/* Nav Links */}
        <nav className="flex-1 px-2 py-3 space-y-1 overflow-y-auto">
          {NAV_ITEMS.filter(item => !item.roleRequired || hasPermission(item.roleRequired)).map((item) => {
            const isActive = location.pathname === item.path
            return (
              <button
                key={item.path}
                onClick={() => navigate(item.path)}
                title={!sidebarOpen ? item.label : undefined}
                className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-left transition-all duration-150 group relative ${
                  isActive
                    ? 'bg-gradient-to-r from-cyan-500/20 to-indigo-500/10 text-cyan-400 border border-cyan-500/30'
                    : 'text-slate-400 hover:text-slate-100 hover:bg-white/5'
                }`}
              >
                <span className="flex-shrink-0">{item.icon}</span>
                {sidebarOpen && (
                  <>
                    <span className="text-xs font-medium flex-1 truncate">{item.label}</span>
                    {isActive && <ChevronRight size={14} className="text-cyan-400" />}
                  </>
                )}
              </button>
            )
          })}
        </nav>

        {/* Sidebar Footer */}
        <div className="px-2 py-3 border-t border-cyber-border space-y-1">
          <button
            onClick={logout}
            className="w-full flex items-center gap-3 px-3 py-2 rounded-lg text-slate-500 hover:text-rose-400 hover:bg-rose-500/10 transition-colors text-xs"
          >
            <LogOut size={16} />
            {sidebarOpen && <span>Sign Out</span>}
          </button>
        </div>
      </aside>

      {/* Main Content Area */}
      <div className="flex flex-col flex-1 min-w-0 overflow-hidden">
        {/* Top Header Bar */}
        <header className="flex items-center justify-between px-6 py-3 border-b border-cyber-border glass-panel flex-shrink-0 z-10">
          <div>
            <h1 className="text-sm font-semibold text-white flex items-center gap-2">
              {currentNav?.label || 'CyberShield AI'}
            </h1>
            <p className="text-[10px] text-slate-500 font-mono">{currentTime.toISOString()}</p>
          </div>

          <div className="flex items-center gap-3">
            {/* Global Search Button */}
            <button
              onClick={() => setCommandOpen(true)}
              className="flex items-center gap-2 px-3 py-1.5 bg-slate-900 border border-slate-700 rounded-lg text-xs text-slate-400 hover:text-cyan-400 hover:border-cyan-500/30 transition-all"
            >
              <Search size={13} />
              <span className="hidden sm:inline">Search...</span>
              <kbd className="px-1.5 py-0.5 bg-slate-800 rounded text-[9px] font-mono border border-slate-700">Ctrl+K</kbd>
            </button>

            {/* Theme Toggle */}
            <button
              onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
              className="p-2 rounded-lg text-slate-400 hover:text-cyan-400 hover:bg-cyan-500/10 transition-colors"
            >
              {theme === 'dark' ? <Sun size={16} /> : <Moon size={16} />}
            </button>

            {/* Notifications Button */}
            <button
              onClick={() => setNotifOpen(true)}
              className="relative p-2 rounded-lg text-slate-400 hover:text-cyan-400 hover:bg-cyan-500/10 transition-colors"
            >
              <Bell size={16} />
              {unreadCount > 0 && (
                <span className="absolute top-1 right-1 w-2 h-2 bg-rose-500 rounded-full animate-ping" />
              )}
            </button>

            {/* User Profile */}
            <div className="flex items-center gap-2 pl-2 border-l border-slate-800">
              <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-indigo-500 to-cyan-500 flex items-center justify-center text-xs font-bold text-white">
                {user?.username?.substring(0, 2).toUpperCase() || 'SA'}
              </div>
              <div className="hidden md:block text-left">
                <div className="text-xs font-semibold text-slate-200">{user?.username}</div>
                <div className="text-[9px] text-cyan-400 font-mono">{user?.role}</div>
              </div>
            </div>
          </div>
        </header>

        {/* Content View with Error Boundary */}
        <main className="flex-1 overflow-y-auto">
          <ErrorBoundary>
            {children}
          </ErrorBoundary>
        </main>
      </div>

      {/* Global Modals & Drawers */}
      <CommandPalette isOpen={commandOpen} onClose={() => setCommandOpen(false)} onNavigate={(p) => navigate(p)} />
      <NotificationDrawer isOpen={notifOpen} onClose={() => setNotifOpen(false)} />
    </div>
  )
}
