
<div align="center">

<img src="https://img.shields.io/badge/Quectosoft%20Technologies%20LLP-Autonomous%20Legal%20%26%20Admin%20Division-01696f?style=for-the-badge&logo=robot&logoColor=white" alt="Quectosoft Technologies LLP"/>


# 🤖 Quectosoft Technologies LLP
## Autonomous Legal & Administration Division — Agentic AI


### *A fully autonomous Legal & Admin organisation that manages contracts, compliance, governance, facilities, security, and operations — from board minutes to visitor passes.*


[![License: QSAL-1.0](https://img.shields.io/badge/License-QSAL--1.0-01696f.svg?style=flat-square)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![OpenClaw](https://img.shields.io/badge/Orchestration-OpenClaw-ff6b35?style=flat-square)](https://github.com/quectosofttech)
[![Hermes-3](https://img.shields.io/badge/Agents-Hermes--3%20%7C%20Ollama-7c3aed?style=flat-square)](https://ollama.com)
[![ChromaDB](https://img.shields.io/badge/Memory-ChromaDB%20%7C%20Redis%20%7C%20PG-e63946?style=flat-square)](https://www.trychroma.com)
[![Docker](https://img.shields.io/badge/Runtime-Docker%20%7C%20K8s-2496ED?style=flat-square&logo=docker&logoColor=white)](https://docker.com)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-❤️-ea4aaa?style=flat-square&logo=github-sponsors)](https://github.com/sponsors/quectosofttech)


<br/>


**Author:** [Subrit Dikshit](mailto:subrit@quectosofttech.com)
**Email:** [subrit@gmail.com](mailto:subrit@gmail.com) · [subrit@quectosofttech.com](mailto:subrit@quectosofttech.com)
**Organisation:** Quectosoft Technologies LLP · Delhi, India


<br/>


> **Submit a legal or admin objective. Watch Corporate Governance, Contracts, IP, Privacy, Employment Law, Litigation, Facilities, Travel, Security, HSE, Events, and ESG agents collaborate autonomously with RAID logs — fully aligned with the main Quectosoft Agentic AI Org.**


<br/>


[🚀 Quick Start](#-quick-start) · [🏢 Dept Scope](#-dept-scope) · [📊 Legal & Admin Functions](#-legal--admin-functions) · [🏗️ Architecture](#-architecture) · [📁 Repo Structure](#-repository-structure) · [🤝 Contribute](#-contributing) · [📄 License](#-license)


</div>

---

## ✨ What This Repo Is

This repository is the **Legal & Administration Division** of the Quectosoft Autonomous Agentic AI Organisation, implemented as a standalone, pluggable Python package.

It provides:

- Legal department agents (governance, contracts, IP, privacy, employment law, litigation, risk, regulatory affairs, corporate transactions, legal ops)
- Administration department agents (facilities, assets, vendors, travel, workplace services, security, HSE, events, ESG)
- RAID-aware planning for each legal/admin objective, returning structured workstreams for OpenClaw DAGs

Use this alongside the main org repo `quectosofttech_autonomous_agentic_ai_org` — this is the Legal & Admin "department" of that virtual company.

---

## 🏢 Dept Scope

### Legal Department

1. Corporate Governance & Compliance
2. Contract Management
3. Intellectual Property (IP) Management
4. Data Privacy & Information Security Legal Support
5. Employment Law Support
6. Litigation & Dispute Management
7. Legal Risk Management
8. Regulatory Affairs
9. Mergers, Acquisitions & Corporate Transactions
10. Legal Operations

### Administration Department

1. Facilities Management
2. Asset Management
3. Vendor Management
4. Procurement & Purchasing
5. Travel & Transportation Management
6. Workplace Services
7. Security Administration
8. Health, Safety & Environment (HSE)
9. Employee Services
10. Office Operations
11. Event Management
12. Sustainability & ESG Support

---

## 📊 Legal & Admin Functions

We encode your full functional spec into `LegalDomain`, `AdminDomain`, and `LEGAL_DOMAIN_ACTIVITIES` / `ADMIN_DOMAIN_ACTIVITIES`.

### 1. Legal Department Functions (Highlights)

- Corporate Governance & Compliance: statutory records, board support, policy frameworks, compliance audits, whistleblower and ethics programs.
- Contract Management: MSAs, SOWs, NDAs, customer/vendor/partner contracts, employment agreements, repository & lifecycle.
- IP Management: patents, trademarks, copyrights, OSS compliance, software licensing, trade secrets.
- Data Privacy & InfoSec Legal: GDPR/DPDP/CCPA compliance, DPAs, cybersecurity legal matters, cross-border transfers, PIAs, breach notices.
- Employment Law: HR policy review, employee relations, disciplinary actions, labor law compliance, harassment and grievance cases.
- Litigation & Disputes: case management, external counsel, customer/vendor disputes, arbitration/mediation, notices, risk/cost tracking.
- Legal Risk & Regulatory Affairs: legal risk assessments, mitigation strategies, ERM support, licenses/registrations, export controls, regulatory inquiries.
- M&A & Corporate Transactions: due diligence, M&A support, investment agreements, restructuring, fundraising.
- Legal Operations: legal budgets, document repositories, KPIs, external counsel management, legal tech.

### 2. Administration Department Functions (Highlights)

- Facilities Management: infra, workspace planning, maintenance, utilities, fit-outs, space utilisation, parking.
- Asset Management: office assets, tagging, inventory, lifecycle, disposal, verification.
- Vendor Management: facility/office service vendors, housekeeping, security, cafeteria, maintenance, SLAs & performance.
- Procurement & Purchasing: office/facility procurement, requisitions, POs, quotations, policy compliance.
- Travel & Transportation: travel bookings, hotels, transport, fleet, travel policy, visa and documentation support.
- Workplace Services: reception, visitors, meeting rooms, seating, mail/courier, events and conferences, helpdesk.
- Security Administration: physical security, access control, visitor access, CCTV, emergency response, security audits, BCP support.
- HSE: workplace safety, evacuation, fire safety, occupational health, safety audits, sustainability programs, waste management.
- Employee Services: ID cards, onboarding/offboarding logistics, accommodation, welfare initiatives, cafeteria.
- Office Operations: daily admin, office policies, budgets, reporting, business continuity, records.
- Events: town halls, leadership meetings, client visits, trainings, celebrations, offsites.
- Sustainability & ESG: energy management, green office, waste reduction, sustainability reporting, environmental compliance.

### 3. Deliverables & KPIs

- Legal deliverables: contracts & agreements, compliance reports, legal opinions, litigation reports, privacy assessments, governance docs, IP and regulatory filings.
- Admin deliverables: facility ops reports, asset inventories, vendor performance, office budgets, security/safety/travel/workplace reports, BCP docs.
- Common KPIs:
  - Legal: contract TAT, audit scores, litigation success rate, legal spend vs budget, regulatory violations, privacy incidents.
  - Admin: facility uptime, asset utilisation, vendor SLA compliance, workplace satisfaction, cost per employee, security incidents, travel cost optimisation.

---

## 🏗️ Architecture

The Legal & Admin Division follows the same 8-tier architecture as the main organisation:

- TIER 1–2: Board & C-Suite (CLO/CHRO/COO sponsor Legal & Admin objectives).
- TIER 3: VP Legal and VP Admin agents orchestrate legal and admin sub-domains.
- TIER 4: Department units — Legal (governance, contracts, IP, privacy, etc.) and Admin (facilities, travel, security, events, ESG).
- TIER 5–7: Safety, execution, and memory layers (RAID engine, OpenClaw DAGs, Hermes-3 agents, MCP memory over Redis/ChromaDB/PostgreSQL/Neo4j).

This repo wires into TIER 3–4 and returns RAID-governed plans that your central approval and RAID engines can act on.

---

## 📁 Repository Structure

```text
quectosofttech-adminandlegal-autonomous-agentic-ai/
│
├── README.md
├── LICENSE
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── pyproject.toml
│
├── config/
│   ├── agents/
│   │   ├── tier3_vp/
│   │   └── tier4_corporate/
│   │       ├── legal/
│   │       └── admin/
│   ├── policies/
│   └── workflows/
│
├── src/
│   └── quectosoft_admin_legal/
│       ├── __init__.py
│       ├── agents/
│       │   ├── base.py                # DeptBaseAgent, RAID primitives
│       │   └── domain_agents.py       # LegalDeptAgent, AdminDeptAgent, and concrete subclasses
│       ├── models/
│       │   └── dept_activities.py     # LegalDomain/AdminDomain + activities mapping
│       ├── services/                  # Integrations (DMS, facilities tools) – TBD
│       └── workflows/
│           └── dept_router.py         # route_legal_request / route_admin_request
│
└── tests/
    ├── unit/
    │   └── test_dept_router.py
    └── integration/
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/Quectosoft-Technologies-LLP/quectosofttech-adminandlegal-autonomous-agentic-ai.git
cd quectosofttech_admin_legal_autonomous_agentic_ai

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .[dev]
pytest
```

To integrate with the main org:

- Use `route_legal_request(org_id, domain, objective, impact_band)` for Legal sub-domains.
- Use `route_admin_request(org_id, domain, objective, impact_band)` for Admin sub-domains.

---

## 🤝 Contributing

We follow the same contribution standards as the main org — see [CONTRIBUTING](CONTRIBUTING.md).

Typical workflow:

```bash
git checkout -b feat/legal-admin-your-feature
pytest
git commit -m "feat(legal-admin): add <feature>"
# Open PR against main branch
```

---

## 📄 License & Governance

- License: [QSAL-1.0](LICENSE) — free for students, researchers, educators, hobbyists, non-profits; commercial use requires license/sponsorship.
- Code of Conduct: [CODE_OF_CONDUCT](CODE_OF_CONDUCT.md)
- Contribution Guidelines: [CONTRIBUTING](CONTRIBUTING.md)

For commercial licensing or questions, contact **Subrit Dikshit** at `subrit@quectosofttech.com`.

---

<div align="center">

**Legal & Admin Division of the Quectosoft Autonomous Agentic AI Organisation**

*From board minutes and NDAs to visitor passes and town halls — fully autonomous, RAID-governed, and enterprise-ready.*

</div>
