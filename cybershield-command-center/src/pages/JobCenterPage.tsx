import React from 'react'
import { Clock, CheckCircle2, AlertCircle, Loader2, Play, Trash2 } from 'lucide-react'
import { useJobStore } from '../store/job_store'

export default function JobCenterPage() {
  const { jobs, activeJobId, setActiveJob } = useJobStore()

  return (
    <div className="p-6 space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-base font-bold text-white flex items-center gap-2">
            <Clock size={18} className="text-cyan-400" />
            Platform Job Center & Background Execution
          </h2>
          <p className="text-xs text-slate-400">Track, monitor, and audit background scan jobs, vulnerability correlation workers, and report exports</p>
        </div>
      </div>

      <div className="glass-card rounded-xl border border-white/5 overflow-hidden">
        <table className="w-full text-xs">
          <thead>
            <tr className="border-b border-white/5 text-slate-500 bg-slate-950/40">
              <th className="px-4 py-3 text-left font-medium">Job ID</th>
              <th className="px-4 py-3 text-left font-medium">Target Scope</th>
              <th className="px-4 py-3 text-left font-medium">Started At</th>
              <th className="px-4 py-3 text-left font-medium">Assets Discovered</th>
              <th className="px-4 py-3 text-left font-medium">Risk Score</th>
              <th className="px-4 py-3 text-left font-medium">Execution Status</th>
            </tr>
          </thead>
          <tbody>
            {jobs.map((job) => (
              <tr key={job.job_id} className="border-b border-white/3 hover:bg-white/2 transition-colors">
                <td className="px-4 py-3 font-mono text-cyan-400 font-semibold">{job.job_id}</td>
                <td className="px-4 py-3 font-mono text-slate-300">{job.target}</td>
                <td className="px-4 py-3 text-slate-500">{job.date}</td>
                <td className="px-4 py-3 text-slate-300 font-mono">{job.assets}</td>
                <td className="px-4 py-3 font-mono font-bold text-emerald-400">{job.risk}</td>
                <td className="px-4 py-3">
                  {job.status === 'COMPLETED' ? (
                    <span className="px-2 py-0.5 bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 rounded-full text-[10px] font-semibold flex items-center gap-1 w-fit">
                      <CheckCircle2 size={12} /> COMPLETED
                    </span>
                  ) : (
                    <span className="px-2 py-0.5 bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 rounded-full text-[10px] font-semibold flex items-center gap-1 w-fit">
                      <Loader2 size={12} className="animate-spin" /> RUNNING
                    </span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
