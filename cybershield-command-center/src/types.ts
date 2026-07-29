export interface Asset {
  device_id: string;
  ip_address: string;
  hostname?: string;
  device_type: string;
  operating_system: string;
  vendor: string;
  network: string;
  services: Array<{ port: number; service_name: string; encryption_supported?: boolean }>;
  discovery_time: string;
  last_updated: string;
}

export interface DashboardMetrics {
  total_assets: number;
  active_hosts: number;
  open_services: number;
  access_points_count: number;
  surveillance_devices_count: number;
  overall_risk_score: number;
  severity_rating: string;
  network_exposure_score: number;
  categories_distribution: Record<string, number>;
  pipeline_module_status: Array<{ module: string; status: string; duration_s: number }>;
}

export interface LogMessage {
  timestamp: string;
  module: string;
  severity: string;
  message: string;
}
