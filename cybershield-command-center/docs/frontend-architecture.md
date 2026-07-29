# CyberShield AI Command Center – Frontend Architecture Documentation

This document describes the design architecture, state management pattern, and component structure of the **CyberShield AI Command Center Frontend (v1.0)**.

---

## Technical Stack & Architecture

- **React 19 + TypeScript + Vite**: Core framework & lightning-fast build tooling.
- **Tailwind CSS**: Modern glassmorphism dark mode SOC design system.
- **TanStack Query v5**: Server state management, query caching, background polling, and auto-refetching.
- **Zustand Stores**:
  - `auth_store.ts`: JWT bearer token, user profile, RBAC role validation (`ADMIN`, `ANALYST`, `VIEWER`).
  - `theme_store.ts`: Dark, Light, and High Contrast mode persistence.
  - `notification_store.ts`: Real-time system notifications & audit event stream.
  - `job_store.ts`: Active scan execution state.
- **Multi-Channel WebSocket Client**: Reconnecting WebSocket client listening on `/api/v1/ws/logs`.

---

## Navigation & Page Routing Matrix

| Route | Page Component | Feature Description | Required RBAC Role |
|---|---|---|---|
| `/login` | `LoginPage.tsx` | Enterprise JWT Authentication Screen | Public |
| `/` | `Dashboard.tsx` | Executive SOC Dashboard & Widgets | `VIEWER` |
| `/asn` | `ASNIntelligencePage.tsx` | Module 1: Live IP/ASN Intelligence Lookup | `VIEWER` |
| `/discovery` | `ScanCenter.tsx` | Module 2: Live Pipeline Scan & Progress Monitor | `ANALYST` |
| `/assets` | `AssetInventory.tsx` | Module 3: Virtualized Master Asset Table & CSV Export | `VIEWER` |
| `/surveillance` | `RiskDashboard.tsx` | Module 4: Cameras, RTSP & CISA/NVD CVE Correlation | `ANALYST` |
| `/wireless` | `AssetInventory.tsx` | Module 5: Access Points & Client Inventory | `ANALYST` |
| `/ai-summary` | `AIInsights.tsx` | Module 6: Multi-Perspective LLM Summaries & Regeneration | `ANALYST` |
| `/reports` | `Reports.tsx` | Module 7: Multi-Format PDF/JSON/CSV Reports | `VIEWER` |
| `/connectors/health` | `ConnectorHealthPage.tsx` | Live `/connectors/health` Status Cards | `VIEWER` |
| `/connectors/metrics` | `ConnectorMetricsPage.tsx` | Live `/connectors/metrics` Telemetry Charts | `ANALYST` |
| `/jobs` | `JobCenterPage.tsx` | Status Tracking for Background Scan Jobs | `ANALYST` |
| `/developer/api-explorer` | `DeveloperApiExplorerPage.tsx` | Interactive API Explorer for Endpoint Testing | `ADMIN` |
| `/users` | `UsersPage.tsx` | RBAC User Role Management | `ADMIN` |
| `/settings` | `SettingsPage.tsx` | Platform Configuration & Manual Dataset Refresh | `ADMIN` |
