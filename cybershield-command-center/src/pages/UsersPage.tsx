import React from 'react'
import { Users, Shield, UserPlus, Key } from 'lucide-react'

const SYSTEM_ACCOUNTS = [
  { id: 'usr-01', username: 'soc_admin', email: 'admin@cybershield.ai', role: 'ADMIN', status: 'ACTIVE', last_login: '2026-07-24 10:30' },
  { id: 'usr-02', username: 'analyst_lead', email: 'analyst@cybershield.ai', role: 'ANALYST', status: 'ACTIVE', last_login: '2026-07-24 09:15' },
  { id: 'usr-03', username: 'auditor_view', email: 'auditor@cybershield.ai', role: 'VIEWER', status: 'ACTIVE', last_login: '2026-07-24 08:00' },
]

export default function UsersPage() {
  return (
    <div className="p-6 space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-base font-bold text-white flex items-center gap-2">
            <Users size={18} className="text-cyan-400" />
            User Access Control & RBAC Management
          </h2>
          <p className="text-xs text-slate-400">Manage user identities, security roles (ADMIN, ANALYST, VIEWER), and access permissions</p>
        </div>
      </div>

      <div className="glass-card rounded-xl border border-white/5 overflow-hidden">
        <table className="w-full text-xs">
          <thead>
            <tr className="border-b border-white/5 text-slate-500 bg-slate-950/40">
              <th className="px-4 py-3 text-left font-medium">User ID</th>
              <th className="px-4 py-3 text-left font-medium">Username</th>
              <th className="px-4 py-3 text-left font-medium">Email</th>
              <th className="px-4 py-3 text-left font-medium">RBAC Role</th>
              <th className="px-4 py-3 text-left font-medium">Status</th>
              <th className="px-4 py-3 text-left font-medium">Last Login</th>
            </tr>
          </thead>
          <tbody>
            {SYSTEM_ACCOUNTS.map(u => (
              <tr key={u.id} className="border-b border-white/3 hover:bg-white/2 transition-colors">
                <td className="px-4 py-3 font-mono text-slate-500">{u.id}</td>
                <td className="px-4 py-3 font-semibold text-slate-200">{u.username}</td>
                <td className="px-4 py-3 text-slate-400 font-mono">{u.email}</td>
                <td className="px-4 py-3">
                  <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                    u.role === 'ADMIN' ? 'bg-rose-500/10 text-rose-400 border border-rose-500/20' :
                    u.role === 'ANALYST' ? 'bg-cyan-500/10 text-cyan-400 border border-cyan-500/20' :
                    'bg-slate-500/10 text-slate-400 border border-slate-500/20'
                  }`}>
                    {u.role}
                  </span>
                </td>
                <td className="px-4 py-3">
                  <span className="px-2 py-0.5 bg-emerald-500/10 text-emerald-400 rounded-full text-[10px] font-semibold border border-emerald-500/20">
                    {u.status}
                  </span>
                </td>
                <td className="px-4 py-3 text-slate-500 font-mono">{u.last_login}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
