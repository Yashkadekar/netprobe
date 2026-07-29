# CyberShield AI – Network Security Posture & Asset Inventory Engine

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Production-ready **Network Security Posture & Asset Inventory Engine** microservice built with **Python 3.12+ (FastAPI)**, **PostgreSQL (SQLAlchemy 2.0)**, **Redis**, **Celery**, **ReportLab PDF Engine**, and **Docker**.

Designed for **authorized network asset discovery, defensive infrastructure cataloging, WAF/Firewall analysis, and security posture evaluation** as a core module of the **CyberShield AI Platform**.

---

## 20 Core Engine Modules

- 🔒 **Target Scope Authorization**: Accepts IPv4, IPv6, CIDR blocks, and ASNs. Enforces authorized boundaries.
- 🌐 **Module 1 - Network Enumeration**: Advertised prefixes, network summary, IPv4/v6 subnets.
- 📐 **Module 2 - Subnet Discovery**: Subnet CIDRs, broadcast/gateway addresses, utilization %, classifications (DMZ, Internal, Cloud).
- 🖥️ **Module 3 - Host Discovery**: Active host status, latency (ms), MAC address, hostname, discovery method.
- 🔍 **Module 4 - Device Identification**: OS fingerprinting (Linux, Windows Server, PAN-OS, FortiOS), vendor, hardware platform, role.
- ⚡ **Module 5 - Service Discovery**: Open service ports (HTTP, HTTPS, SSH, PostgreSQL, DNS, RDP), banners, versions, TLS/SSL checks.
- 🗺️ **Module 6 - Network Topology**: Gateway relationships, routing topology, network segments.
- 🔎 **Module 7 - DNS Intelligence**: Forward/Reverse DNS resolution, domain mapping, DNS records.
- 📦 **Module 8 - Asset Inventory**: Master asset inventory indexed with unique Device IDs.
- 📊 **Module 9 - Change Detection**: Delta tracking between discovery scans (new devices, decommissioned hosts, IP drifts).
- 🧠 **Module 10 - AI Network Health**: Health score, OS distribution statistics, hardening recommendations.
- 📋 **Module 11 - Port & Service Inventory**: Detailed inventory for HTTP/S, SSH, FTP, SMTP, DNS, DHCP, NTP, SNMP, LDAP, SMB, RDP, SIP, RTSP, MQTT, Telnet, MySQL, PostgreSQL, MSSQL, MongoDB, Redis.
- 🕸️ **Module 12 - Network Topology Mapping**: Layer-3 topology graphs with exportable **Mermaid.js** and **GraphML** XML formats.
- 🛡️ **Module 13 - Security Infrastructure Identification**: Catalogs Firewalls (Palo Alto, Fortinet, Cisco, Check Point), WAFs (Cloudflare, AWS WAF, Azure WAF), IDS/IPS, Reverse Proxies, VPN Gateways, and Load Balancers.
- 🔥 **Module 14 - Firewall Analysis**: Filtering posture, accessible vs restricted services, least-privilege rule recommendations.
- 👁️ **Module 15 - IDS / IPS Assessment**: Detection indicators, protection coverage, protected subnets, monitoring gap recommendations.
- 🏛️ **Module 16 - DMZ Architecture Analysis**: Internet-facing assets vs internal trust zones with Mermaid trust boundary diagrams.
- 🛡️ **Module 17 - WAF Identification**: WAF vendors, deployment mode, SSL termination status, protected applications.
- 📚 **Module 18 - Defensive Knowledge Base**: Educational documentation on Zero Trust architecture, DMZ design principles, and hardening practices.
- 📈 **Module 19 - AI Security Posture Analysis**: Exposure Score (0-100), Asset Criticality Score, Service Exposure Index, and prioritized remediation actions.
- 📄 **Module 20 - Multi-Format Security Reports**: Export formats in `JSON`, `PDF`, `CSV`, `GraphML`, `Mermaid`, and `OpenAPI`.

---

## REST API Summary

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/intelligence/analyze` | Start master AI intelligence & risk analysis job |
| `GET` | `/api/v1/intelligence/devices` | ML device classification matrix & predictions |
| `GET` | `/api/v1/intelligence/os` | OS fingerprinting prediction matrix |
| `GET` | `/api/v1/intelligence/risk` | Overall risk score (0-100), severity & factors |
| `GET` | `/api/v1/intelligence/anomalies` | Unsupervised machine learning anomaly findings |
| `GET` | `/api/v1/intelligence/knowledge-graph` | Asset Knowledge Graph nodes and edges |
| `GET` | `/api/v1/intelligence/trends` | Historical asset growth & risk score trends |
| `GET` | `/api/v1/intelligence/reports/{id}/pdf` | Download executive PDF central intelligence report |
| `POST` | `/api/v1/discovery/start` | Start discovery scan and return 20-module report |
| `POST` | `/api/v1/surveillance/discover` | Start authorized surveillance & IoT asset discovery scan |
| `POST` | `/api/v1/wireless/discover` | Start authorized wireless infrastructure assessment scan |
| `GET` | `/api/v1/wireless/access-points` | List Access Points (Cisco Meraki, Aruba, Ubiquiti) |
| `GET` | `/api/v1/wireless/clients` | Wireless client inventory and AP associations |
| `GET` | `/api/v1/security/posture` | Get AI exposure score and security posture |
| `GET` | `/api/v1/security/infrastructure` | Catalog Firewalls, WAFs, IDS/IPS, and Load Balancers |
| `GET` | `/api/v1/topology/mermaid` | Export network topology as Mermaid.js diagram |
| `GET` | `/api/v1/topology/graphml` | Export network topology as GraphML XML for yEd/Gephi |
| `GET` | `/api/v1/knowledge-base` | Query defensive security architecture topics |
| `GET` | `/api/v1/reports/{id}/pdf` | Download publication-ready executive PDF report |
| `GET` | `/api/v1/reports/{id}/csv` | Export master asset inventory as CSV spreadsheet |
| `GET` | `/api/v1/reports/{id}/json` | Download raw JSON report |
| `POST` | `/api/v1/auth/register` | Register API user with RBAC role |
| `POST` | `/api/v1/auth/login` | Login and receive JWT access token |
| `GET` | `/api/v1/health` | Health & readiness probe |

---

## Quickstart & Verification

```bash
# 1. Navigate to directory
cd C:\Users\Acer\.gemini\antigravity\scratch\cybershield-network-discovery

# 2. Run pytest suite (20/20 PASSED)
python -m pytest tests/ -v

# 3. Start FastAPI dev server
python -m uvicorn app.main:app --reload --port 8000
```
