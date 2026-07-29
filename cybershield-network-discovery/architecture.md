# CyberShield AI – Network Security Posture & Asset Inventory Engine Architecture Guide

## Overview

The **Network Security Posture & Asset Inventory Engine** is a high-performance, decoupled microservice built with **Python 3.12+ (FastAPI)**, **PostgreSQL (SQLAlchemy 2.0)**, **Redis**, **Celery**, **ReportLab PDF Engine**, and **Docker**.

It provides 20 modular discovery, inventory, security infrastructure cataloging, DMZ trust boundary analysis, AI posture scoring, and multi-format report export capabilities.

---

## 20 Core Modules Architectural Flow

```
                     +---------------------------------------+
                     | Authorized IP / CIDR / ASN Target     |
                     +---------------------------------------+
                                         |
                                         v
                     +---------------------------------------+
                     |  Scope & Authorization Guard Service  |
                     +---------------------------------------+
                                         |
                                         v
                     +---------------------------------------+
                     |   Protocol Connector Layer (`app/connectors`)
                     | (ICMP, TCP, DNS, Banner & TLS Probes) |
                     +---------------------------------------+
                                         |
                                         v
       +-------------------------------------------------------------------+
       |                   Master Discovery Orchestrator                   |
       +-------------------------------------------------------------------+
         |         |         |         |         |         |         |
         v         v         v         v         v         v         v
     +-------+ +-------+ +-------+ +-------+ +-------+ +-------+ +-------+
     |Mod 1: | |Mod 2: | |Mod 3: | |Mod 4: | |Mod 5: | |Mod 6: | |Mod 7: |
     |Network| |Subnet | | Host  | |Device | |Service| |Topol. | |  DNS  |
     |Enum.  | |Discov.| |Discov.| |Finger.| |Discov.| |Graph  | | Intel |
     +-------+ +-------+ +-------+ +-------+ +-------+ +-------+ +-------+
         |         |         |         |         |         |         |
         +---------+---------+----+----+---------+---------+---------+
                                  |
                                  v
                      +-----------------------+
                      | Mod 8: Asset Inventory|
                      | & Mod 9: Delta Diff   |
                      +-----------------------+
                                  |
                                  v
     +-----------------------------------------------------------------+
     |                 Modules 11-19 Security Posture                  |
     | Mod 11: Expanded Service Inventory   Mod 12: GraphML / Mermaid   |
     | Mod 13 & 17: Security Infrastructure Mod 14: Firewall Analysis |
     | Mod 15: IDS/IPS Coverage Assessment  Mod 16: DMZ Boundaries     |
     | Mod 18: Defensive Knowledge Base     Mod 19: AI Posture Score   |
     +-----------------------------------------------------------------+
                                  |
                                  v
                      +-----------------------+
                      | Platform Event Bus    |
                      | (`AssetDiscovered` /  |
                      |  `PostureChanged`)    |
                      +-----------------------+
                                  |
          +-----------------------+-----------------------+
          |                                               |
          v                                               v
+-----------------------+                       +-----------------------+
|  Multi-Format Exports |                       | ReportLab PDF Engine  |
| JSON, CSV, GraphML,   |                       |  (Executive Document) |
| Mermaid.js, OpenAPI   |                       |                       |
+-----------------------+                       +-----------------------+
```

---

## Shared Platform Architecture

1. **Protocol Connectors (`app/connectors/`)**: Abstract base classes separating raw network socket probes from business logic services.
2. **Graph Engine Core (`app/graph/`)**: Dedicated topology builder emitting JSON graph models, **Mermaid.js** flowcharts, and **GraphML** XML.
3. **Platform Event Bus (`app/events/`)**: Asynchronous Publisher/Subscriber bus broadcasting `AssetDiscoveredEvent` and `SecurityPostureChangedEvent` for future CyberShield AI platform modules (Threat Intel, OSINT, IOC Correlation, Malware Analysis).
4. **Modular AI Engine (`app/ai_engine/`)**: Posture score evaluator, least-privilege rule hardener, and attack surface correlator.
