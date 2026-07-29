# CyberShield AI Platform – Connector Architecture & Provider Reference

This document provides a comprehensive operational reference for the **CyberShield AI Platform Connector Layer** (`app/platform/connectors/`, `providers/`, `services/`).

---

## Connector Architecture Overview

```
Business Microservices (Module 1 - 7)
       │
       v
Connector Orchestrators (IPIntelligenceService, ThreatIntelligenceService, VulnerabilityService)
       │
       v
Connector Registry & Circuit Breakers (IPInfo, AbuseIPDB, BGPView, RDAP, MacVendors, CISA, NVD, OpenAI)
       │
       v
External APIs / Redis TTL Cache / Graceful Fallback DTOs
```

---

## Provider Reference Table

| Provider Name | Purpose | Base Endpoint | Rate Limit | Required API Key | Cache TTL | Fallback Strategy |
|---|---|---|---|---|---|---|
| **IPinfo** | Geolocation, ASN, Organization, Hostname | `https://ipinfo.io/{ip}/json` | 50,000 req/mo (Free) | `IPINFO_API_KEY` (Optional) | 24 Hours (`86400s`) | Internal Scope IPProfile |
| **AbuseIPDB** | IP Abuse Confidence Score, Reports | `https://api.abuseipdb.com/api/v2/check` | 1,000 req/day (Free) | `ABUSEIPDB_API_KEY` (Optional) | 1 Hour (`3600s`) | 0 Score Unauthenticated Profile |
| **BGPView** | ASN Name, Country, Allocated BGP Prefixes | `https://api.bgpview.io/asn/{asn}` | Unlimited | None | 24 Hours (`86400s`) | Synthetic BGP Prefix Profile |
| **RDAP** | WHOIS Registration & Network Handle | `https://rdap.org/ip/{ip}` | Unlimited | None | 24 Hours (`86400s`) | Local Network Scope RDAP DTO |
| **MacVendors** | Ethernet MAC OUI Hardware Resolution | `https://api.macvendors.com/{mac}` | 2 req/sec | `MACVENDORS_API_KEY` (Optional) | 30 Days (`2592000s`) | OUI Signature Pattern Matcher |
| **CISA KEV** | Known Exploited Vulnerabilities Catalog | `https://www.cisa.gov/.../known_exploited_vulnerabilities.json` | Unlimited | None | 12 Hours (`43200s`) | Local Critical KEV Feed |
| **NVD** | NIST CVE Details, CVSS v3.1 Scores | `https://services.nvd.nist.gov/rest/json/cves/2.0` | 5 req/30s (No Key) / 50 req/30s (With Key) | `NVD_API_KEY` (Optional) | 24 Hours (`86400s`) | Synthetic CVE Advisory Profile |
| **OpenAI** | LLM Synthesis & SOC Alert Summaries | `https://api.openai.com/v1/chat/completions` | Provider Tier Dependent | `OPENAI_API_KEY` (Optional) | Invalidates on scan | Rule-Based Multi-Style Synthesis |

---

## Environment Variables & Pydantic Configuration

Set your keys in `.env` (automatically copied from `.env.example` on startup):

```env
IPINFO_API_KEY=
ABUSEIPDB_API_KEY=
MACVENDORS_API_KEY=
NVD_API_KEY=
OPENAI_API_KEY=

# Dynamic Cache TTLs (Seconds)
CACHE_TTL_ASN=86400
CACHE_TTL_RDAP=86400
CACHE_TTL_ABUSEIPDB=3600
CACHE_TTL_MACVENDOR=2592000
CACHE_TTL_NVD=86400
CACHE_TTL_CISA=43200
```

---

## Health & Metrics Endpoints

- **Provider Health Check**: `GET /api/v1/connectors/health`
- **Connector Telemetry & Performance Metrics**: `GET /api/v1/connectors/metrics`
- **Manual Background Refresh Trigger**: `POST /api/v1/connectors/refresh`
