# CyberShield AI – ASN & ISP Intelligence Engine

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Production-ready, standalone **ASN & ISP Intelligence Engine** microservice built with **Python 3.12+ (FastAPI)**, **PostgreSQL (SQLAlchemy 2.0)**, **Redis**, **Celery**, **ReportLab PDF Engine**, and **Docker**.

Designed as a decoupled backend module for the wider **CyberShield AI Toolkit**, exposing clean REST APIs ready for consumption by React/Vite dashboards, mobile apps, or backend API gateways.

---

## Key Features

- 🔒 **Input Validation Guard**: Accepts public IPv4 & IPv6 addresses. Automatically rejects private (RFC 1918), loopback, link-local, multicast, and reserved IP ranges with HTTP 400 Bad Request.
- 📡 **Module 1 - ASN Resolution**: Resolves ASN, Organization, RIR Registry (ARIN, RIPE NCC, APNIC, AFRINIC, LACNIC), Country, CIDR, Allocation date.
- 🌐 **Module 2 - IP Prefix Enumeration**: BGP prefix discovery, IPv4/v6 subnets, visibility stats, route origins.
- 🏢 **Module 3 - ISP Profile**: Parent organization, HQ, NOC/Abuse/Tech contact cards, business categories.
- 🔗 **Module 4 - Peering Intelligence**: Upstreams, downstreams, IXP links, neighbor ASNs, and topology graph metrics.
- 🏢 **Module 5 - Multi-ASN Detection**: Correlates multi-ASN holdings across regional RIR registries.
- 📋 **Module 6 - WHOIS/RDAP Normalization**: Normalized NET domain ranges, registrants, and abuse compliance details.
- 🛡️ **Module 7 - BGP Security**: Route history, stability index, hijacking indicators, RPKI ROA cryptographic verification.
- 🔎 **Module 8 - DNS & Reverse Lookup**: PTR record discovery, FCrDNS forward-confirmed reverse validation.
- 🧠 **Module 9 - AI Risk Analysis Engine**: Automated ISP Risk Score (0-100), reputation, trust level, threat matrix (Spam, Malware, Botnet, DDoS, Phishing), and human-readable executive summaries.
- 📜 **Module 10 - Data Provenance**: Complete per-field auditability with data sources, APIs, collection timestamps, and confidence scores (0.0-1.0).
- 📄 **Executive PDF Reports**: Generates publication-grade PDF reports with ReportLab featuring visual risk badges, tables, and provenance logs.

---

## Project Structure

```
cybershield-asn-engine/
├── app/
│   ├── main.py                  # FastAPI Application Entrypoint & OpenAPI config
│   ├── core/                    # Config, Security, Database, Redis, Logging, Exceptions
│   ├── models/                  # PostgreSQL SQLAlchemy ORM Models
│   ├── schemas/                 # Pydantic Schemas & Request/Response DTOs
│   ├── repositories/            # Data Access Layer (Repository Pattern)
│   ├── services/                # Business Logic Modules (1 to 10 + PDF Engine)
│   ├── api/                     # REST API V1 Routers & Endpoints
│   ├── tasks/                   # Celery Async Background Worker Tasks
│   └── utils/                   # External API Wrappers & Helpers
├── tests/                       # Pytest Unit & Integration Tests
├── Dockerfile                   # Web Application Container
├── Dockerfile.celery            # Celery Background Worker Container
├── docker-compose.yml           # Multi-Container Service Orchestration
├── requirements.txt             # Python Dependencies
├── .env.example                 # Environment configuration template
├── README.md                    # Main Documentation
└── architecture.md              # System Architecture & Flow Guide
```

---

## Quickstart Guide

### Option 1: Local Execution

1. Clone or navigate to directory:
   ```bash
   cd C:\Users\Acer\.gemini\antigravity\scratch\cybershield-asn-engine
   ```
2. Install Python dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Run FastAPI dev server:
   ```bash
   python -m uvicorn app.main:app --reload --port 8000
   ```
4. Access interactive Swagger API documentation at:
   `http://localhost:8000/docs`

### Option 2: Docker Compose

Start all services (FastAPI, PostgreSQL, Redis, Celery worker):
```bash
docker-compose up --build
```

---

## API Documentation Summary

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/asn/analyze` | Analyze public IP and return 10-module JSON report |
| `GET` | `/api/v1/report/{id}` | Get investigation status and raw JSON report |
| `GET` | `/api/v1/report/{id}/pdf` | Download publication-ready PDF report |
| `GET` | `/api/v1/report/{id}/json` | Download JSON report file |
| `GET` | `/api/v1/asn/{asn}` | Lookup ASN history and prefix statistics |
| `GET` | `/api/v1/isp/{name}` | Query ISP profile and contact card |
| `GET` | `/api/v1/history` | List recent investigations with pagination |
| `GET` | `/api/v1/cache` | Inspect Redis cache connection status |
| `DELETE` | `/api/v1/cache/purge` | Purge intelligence cache |
| `POST` | `/api/v1/auth/register` | Register new API user |
| `POST` | `/api/v1/auth/login` | Login and retrieve OAuth2 JWT token |
| `GET` | `/api/v1/health` | Health & readiness probe |

---

## Running Tests

Execute full test suite:
```bash
python -m pytest tests/ -v
```
