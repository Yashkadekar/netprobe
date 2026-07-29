import { create } from 'zustand'
import { ScanJob } from '../api/openapi_types'

interface JobState {
  jobs: ScanJob[]
  activeJobId: string | null
  setActiveJob: (jobId: string | null) => void
  addJob: (job: ScanJob) => void
  updateJobStatus: (jobId: string, status: ScanJob['status']) => void
}

const INITIAL_JOBS: ScanJob[] = [
  { job_id: 'JOB-A3F91B', target: '10.0.0.0/16', date: '2026-07-22 09:14', assets: 91, risk: 31.2, status: 'COMPLETED' },
  { job_id: 'JOB-C72E4D', target: '172.16.0.0/24', date: '2026-07-21 16:55', assets: 24, risk: 18.7, status: 'COMPLETED' },
  { job_id: 'JOB-88AB12', target: '192.168.100.0/24', date: '2026-07-20 11:30', assets: 15, risk: 42.0, status: 'COMPLETED' }
]

export const useJobStore = create<JobState>((set) => ({
  jobs: INITIAL_JOBS,
  activeJobId: null,
  setActiveJob: (activeJobId) => set({ activeJobId }),
  addJob: (job) => set((state) => ({ jobs: [job, ...state.jobs], activeJobId: job.job_id })),
  updateJobStatus: (jobId, status) => set((state) => ({
    jobs: state.jobs.map(j => j.job_id === jobId ? { ...j, status } : j)
  }))
}))
