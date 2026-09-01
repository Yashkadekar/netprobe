# Netprobe / CyberShield AI Toolkit

Welcome to the **Netprobe** repository, home to the **CyberShield AI Toolkit**. This repository contains a suite of tools for network intelligence, security posture assessment, and asset discovery.

This repository is organized into a monorepo structure containing three primary components:

## 1. CyberShield ASN Engine (`/cybershield-asn-engine`)

A production-ready **ASN & ISP Intelligence Engine** microservice built with **Python 3.12+ (FastAPI)**, **PostgreSQL**, and **Redis**. 

- **Purpose**: Resolves ASN, Organization, RIR Registry, IP Prefix Enumeration, ISP Profiles, Peering Intelligence, and performs AI Risk Analysis.
- **Key Features**: 10 distinct intelligence modules, publication-grade PDF report generation, WHOIS/RDAP normalization, and BGP security analysis.
- **Documentation**: See [cybershield-asn-engine/README.md](cybershield-asn-engine/README.md) for full API details and setup instructions.

## 2. CyberShield Network Discovery (`/cybershield-network-discovery`)

A production-ready **Network Security Posture & Asset Inventory Engine** microservice built with **Python 3.12+ (FastAPI)**, **PostgreSQL**, and **Redis**.

- **Purpose**: Authorized network asset discovery, defensive infrastructure cataloging, WAF/Firewall analysis, and security posture evaluation.
- **Key Features**: 20 core engine modules including Host/Service Discovery, Network Topology Mapping (Mermaid.js/GraphML), AI Security Posture Analysis, and automated anomaly detection.
- **Documentation**: See [cybershield-network-discovery/README.md](cybershield-network-discovery/README.md) for full API details and setup instructions.

## 3. CyberShield Command Center (`/cybershield-command-center`)

The central frontend dashboard for interacting with the backend intelligence engines.

- **Stack**: React 19, TypeScript, Vite, Tailwind CSS, Zustand, and React Router.
- **Purpose**: Provides a rich, interactive UI for visualizing network topologies, viewing intelligence reports, and managing security postures.
- **Setup**:
  ```bash
  cd cybershield-command-center
  npm install
  npm run dev
  ```

---

## Getting Started

Each module is designed to be run independently or orchestrated together (via Docker Compose).

### Prerequisites

- **Python 3.12+** (for backend services)
- **Node.js 18+** (for frontend)
- **Docker & Docker Compose** (for containerized deployments)
- **PostgreSQL & Redis** (if running backend services locally without Docker)

For detailed deployment and development instructions, please refer to the `README.md` files located in each respective subdirectory.

## License

This project is licensed under the MIT License. See individual module directories for more details.
