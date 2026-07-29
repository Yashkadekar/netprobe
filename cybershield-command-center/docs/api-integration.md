# CyberShield AI Command Center – API Integration Guide

This document maps every frontend feature page to its corresponding FastAPI backend endpoint.

---

## Endpoint Mapping Matrix

| Backend API Endpoint | HTTP Method | Frontend Service / Page | Purpose |
|---|---|---|---|
| `/api/v1/auth/login` | `POST` | `auth_store.ts` / `LoginPage` | Authenticate user & issue JWT bearer token |
| `/api/v1/dashboard` | `GET` | `Dashboard.tsx` | Fetch executive metrics, risk score, asset counts |
| `/api/v1/scan/start` | `POST` | `ScanCenter.tsx` | Trigger live discovery pipeline scan for CIDR/IP |
| `/api/v1/assets` | `GET` | `AssetInventory.tsx` | Master asset matrix with filters & sorting |
| `/api/v1/topology` | `GET` | `Topology.tsx` | Fetch D3 network topology graph nodes & edges |
| `/api/v1/risk` | `GET` | `RiskDashboard.tsx` | Fetch risk assessment, anomalies, remediation actions |
| `/api/v1/reports` | `GET` | `Reports.tsx` | Fetch report history list |
| `/api/v1/reports/{id}/pdf` | `GET` | `Reports.tsx` | Download Executive PDF report |
| `/api/v1/reports/csv` | `GET` | `AssetInventory.tsx` / `Reports.tsx` | Download CSV asset inventory |
| `/api/v1/topology/graphml` | `GET` | `Reports.tsx` | Download GraphML network graph |
| `/api/v1/ai-summary` | `GET` | `AIInsights.tsx` | Fetch LLM Executive, Technical, SOC Analyst, Compliance summaries |
| `/api/v1/connectors/health` | `GET` | `ConnectorHealthPage.tsx` | Real-time status for all 8 API providers |
| `/api/v1/connectors/metrics` | `GET` | `ConnectorMetricsPage.tsx` | Operational telemetry (requests, latency, cache hits) |
| `/api/v1/connectors/refresh` | `POST` | `SettingsPage.tsx` | Trigger manual background dataset sync for CISA KEV & NVD |
| `/api/v1/ws/logs` | `WebSocket` | `ws_client.ts` / `ScanCenter.tsx` | Live streaming log feed & scan progress steps |
