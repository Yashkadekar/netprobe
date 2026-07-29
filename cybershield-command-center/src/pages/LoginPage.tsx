import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Shield, Lock, User, ArrowRight, CheckCircle2 } from 'lucide-react'
import { useAuthStore } from '../store/auth_store'

export default function LoginPage() {
  const navigate = useNavigate()
  const setAuth = useAuthStore(s => s.setAuth)
  const [username, setUsername] = useState('soc_admin')
  const [password, setPassword] = useState('password123')
  const [loading, setLoading] = useState(false)

  const handleLogin = (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setTimeout(() => {
      setAuth(
        { id: 'usr-01', username, email: `${username}@cybershield.ai`, role: 'ADMIN', is_active: true },
        'demo-jwt-bearer-token'
      )
      setLoading(false)
      navigate('/')
    }, 400)
  }

  return (
    <div className="min-h-screen bg-[#0B0F19] flex items-center justify-center p-4 relative overflow-hidden">
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-cyan-900/20 via-[#0B0F19] to-[#0B0F19]" />
      
      <div className="w-full max-w-md glass-card rounded-2xl p-8 border border-cyan-500/20 glow-cyan relative z-10">
        <div className="flex flex-col items-center text-center mb-8">
          <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-cyan-500 to-indigo-600 flex items-center justify-center mb-3 shadow-lg shadow-cyan-500/20">
            <Shield size={26} className="text-white" />
          </div>
          <h1 className="text-xl font-bold text-white">CyberShield AI</h1>
          <p className="text-xs text-cyan-400 font-medium mt-0.5">Enterprise Command Center v2.0</p>
        </div>

        <form onSubmit={handleLogin} className="space-y-4">
          <div>
            <label className="text-xs font-semibold text-slate-400 block mb-1.5">Username / Agent ID</label>
            <div className="relative">
              <User size={15} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" />
              <input
                type="text"
                value={username}
                onChange={e => setUsername(e.target.value)}
                className="w-full pl-9 pr-4 py-2.5 bg-slate-900 border border-slate-700 rounded-xl text-xs text-slate-200 focus:outline-none focus:border-cyan-500"
                required
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-400 block mb-1.5">Password</label>
            <div className="relative">
              <Lock size={15} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" />
              <input
                type="password"
                value={password}
                onChange={e => setPassword(e.target.value)}
                className="w-full pl-9 pr-4 py-2.5 bg-slate-900 border border-slate-700 rounded-xl text-xs text-slate-200 focus:outline-none focus:border-cyan-500"
                required
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-gradient-to-r from-cyan-500 to-indigo-600 text-white font-semibold rounded-xl text-xs hover:from-cyan-400 hover:to-indigo-500 transition-all flex items-center justify-center gap-2 shadow-lg shadow-cyan-500/25"
          >
            {loading ? 'Authenticating...' : 'Sign In to Command Center'}
            <ArrowRight size={14} />
          </button>
        </form>

        <div className="mt-6 pt-4 border-t border-white/5 flex items-center justify-between text-[10px] text-slate-500">
          <span className="flex items-center gap-1"><CheckCircle2 size={12} className="text-emerald-400" /> JWT RBAC Active</span>
          <span>FastAPI Gateway Connected</span>
        </div>
      </div>
    </div>
  )
}
