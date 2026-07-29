const API_BASE = '/api/v1'

export async function fetchDashboard(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/dashboard?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch dashboard')
  return res.json()
}

export async function fetchAssets(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/assets?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch assets')
  return res.json()
}

export async function fetchTopology(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/topology?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch topology')
  return res.json()
}

export async function fetchRisk(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/risk?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch risk')
  return res.json()
}

export async function fetchAISummary(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/ai-summary?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch AI summary')
  return res.json()
}

export async function fetchReports() {
  const res = await fetch(`${API_BASE}/reports`)
  if (!res.ok) throw new Error('Failed to fetch reports')
  return res.json()
}

export async function startScan(target: string) {
  const res = await fetch(`${API_BASE}/scan/start?target=${encodeURIComponent(target)}`, { method: 'POST' })
  if (!res.ok) throw new Error('Scan failed to start')
  return res.json()
}

export async function fetchIntelligenceRisk(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/intelligence/risk?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch intelligence risk')
  return res.json()
}

export async function fetchAnomalies(target = '192.168.1.0/24') {
  const res = await fetch(`${API_BASE}/intelligence/anomalies?target=${encodeURIComponent(target)}`)
  if (!res.ok) throw new Error('Failed to fetch anomalies')
  return res.json()
}
