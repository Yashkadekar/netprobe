export interface UserProfile {
  id: string
  username: string
  email: string
  role: 'ADMIN' | 'ANALYST' | 'VIEWER'
  is_active: boolean
  last_login?: string
}

export interface DashboardMetrics {
  total_assets: number
  active_hosts: number
  open_services: number
  access_points_count: number
  surveillance_devices_count: number
  overall_risk_score: number
  severity_rating: 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL'
  network_exposure_score: number
  categories_distribution: Record<string, number>
  pipeline_module_status: Array<{
    module: string
    status: 'COMPLETED' | 'RUNNING' | 'QUEUED' | 'ERROR'
    duration_s: number
  }>
}

export interface IPProfile {
  ip: string
  asn?: string
  organization?: string
  country?: string
  city?: string
  hostname?: string
  reputation_score?: number
  abuse_confidence_score?: number
  total_abuse_reports?: number
  allocated_prefixes?: string[]
  source?: string
}

export interface CVEProfile {
  cve_id: string
  description: string
  cvss_score: number
  severity: 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL'
  vector_string?: string
  is_known_exploited?: boolean
  cisa_action_required?: string
  published_date?: string
  source?: string
}

export interface Asset {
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

export interface ConnectorHealthItem {
  status: 'healthy' | 'warning' | 'error'
  mode: 'authenticated' | 'public' | 'anonymous' | 'unconfigured' | 'rule_based' | 'circuit_open'
}

export type ConnectorHealthResponse = Record<string, ConnectorHealthItem>

export interface ConnectorMetricItem {
  total_requests: number
  successful_requests: number
  failed_requests: number
  average_latency_ms: number
  cache_hits: number
  cache_misses: number
  rate_limit_events: number
}

export type ConnectorMetricsResponse = Record<string, ConnectorMetricItem>

export interface ScanJob {
  job_id: string
  target: string
  date: string
  assets: number
  risk: number
  status: 'COMPLETED' | 'RUNNING' | 'FAILED' | 'QUEUED'
}

export interface AISummaries {
  executive_summary: string
  technical_summary: string
  soc_analyst_alert: string
  compliance_summary: string
}
