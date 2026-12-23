# 🔍 Automated Compliance Auditor

> **Repository Scope — Sanitized Architecture & Methodology Case Study**
> This repository documents production architecture, controls, and repeatable methodology only. Proprietary implementation code, client data, credentials, and internal hosts are intentionally excluded. Directory trees and CLI examples below illustrate the reference design blueprint.


> LLM-powered compliance automation platform that auto-answers security questionnaires, monitors multi-framework compliance (ISO 27001, SOC 2, GDPR, CCPA, DPDPA), and streamlines TPRM workflows.

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-886FBF?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

---

## 🎯 Problem Statement

Enterprise security teams spend hundreds of hours annually responding to vendor security questionnaires, TPRM assessments, and compliance audits. Most questions are repetitive across frameworks. This tool uses an LLM-powered knowledge base to auto-generate accurate, evidence-backed responses in seconds.

## ✨ Key Features

- **LLM-Powered RFP Engine** — Auto-answers security questionnaires, vendor TPRM forms, and DPIA/PIA documents using Gemini/Claude
- **Multi-Framework Monitoring** — Continuous compliance tracking across ISO 27001, SOC 2, GDPR, CCPA, and DPDPA
- **Policy Modernization** — LLM-assisted review of governance policies to purge legacy clauses and harmonize language
- **Evidence Vault Integration** — Auto-links responses to audited SOC 2, ISO, and penetration test artifacts
- **TPRM Package Builder** — Generates complete third-party risk assessment response packages with architecture diagrams

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│           Compliance Auditor Platform        │
├──────────────┬──────────────┬───────────────┤
│  RFP Engine  │   Policy     │    TPRM       │
│  (LLM Auto-  │   Reviewer   │   Package     │
│   Answer)    │   (54+ Docs) │   Builder     │
├──────────────┴──────────────┴───────────────┤
│          Knowledge Base (RAG Pipeline)       │
│  ┌─────────┐ ┌──────────┐ ┌──────────────┐ │
│  │ SOC 2   │ │ ISO Docs │ │ PenTest Rpts │ │
│  │ Reports │ │ & SOPs   │ │ & Evidence   │ │
│  └─────────┘ └──────────┘ └──────────────┘ │
├─────────────────────────────────────────────┤
│            Gemini / Claude LLM API          │
└─────────────────────────────────────────────┘
```

## 📂 Repository Structure

```
├── src/
│   ├── rfp_engine/              # Security questionnaire auto-responder
│   ├── policy_reviewer/         # LLM-assisted policy analysis
│   ├── tprm_builder/            # TPRM package generator
│   ├── knowledge_base/          # RAG pipeline & document ingestion
│   └── monitoring/              # Continuous compliance dashboard
├── templates/
│   ├── iso27001_checklist.yaml
│   ├── soc2_evidence_map.yaml
│   ├── gdpr_dsar_workflow.yaml
│   └── tprm_response_template.md
├── tests/
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

```bash
git clone https://github.com/chinmay-dhok/Automated-Compliance-Auditor.git
cd Automated-Compliance-Auditor

python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env with your Gemini API key

# Run the RFP engine
python -m src.rfp_engine --input questionnaire.csv --output responses.md
```

## 📊 Impact Metrics

| Metric | Before | After |
|---|---|---|
| Questionnaire Response Time | 3–5 days | < 2 hours |
| Policies Reviewed | Manual, ad-hoc | 54 policies modernized |
| Compliance Frameworks Covered | ISO 27001 only | ISO, SOC 2, GDPR, CCPA, DPDPA |
| TPRM Package Assembly | 1–2 weeks | < 1 day |

## 📬 Author

**Chinmay Dhok** — Senior Information Security Analyst
- [LinkedIn](https://linkedin.com/in/chinmaydhok) | [GitHub](https://github.com/chinmay-dhok)

## 📝 License

MIT License — see [LICENSE](./LICENSE) for details.
