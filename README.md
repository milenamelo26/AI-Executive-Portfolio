# Cognitive Talent Alignment Engine 🎯

### *Multi-agent ReAct pipeline for bias-free candidate evaluation — DEI compliance enforced mathematically, not as a policy.*

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Gemini](https://img.shields.io/badge/Gemini_1.5_Pro-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![Pydantic](https://img.shields.io/badge/Pydantic_v2-E92063?style=for-the-badge)](https://docs.pydantic.dev)

---

## The Problem

Talent evaluation is systematically broken — not because hiring managers are malicious, but because the signals they act on are wrong. Name, university pedigree, gender markers, communication style: none of these predict technical capability. All of them predict who gets hired.

I spent 8+ years as a Chief People Officer watching this happen in FinTech at scale. I saw strong engineers eliminated in the first round because their profile didn't pattern-match to a mental model. I saw weaker candidates advance because they fit a template.

The fix isn't a checklist. It's an evaluation system that structurally cannot see proxy variables — only documented technical evidence.

---

## The Solution

A multi-agent **ReAct pipeline** (Reasoning + Action) using **Gemini 1.5 Pro** that evaluates candidates strictly on technical merit via a mathematical rubric, then validates alignment through a decoupled **LLM-as-a-Judge** layer.

The engine doesn't ask humans to be less biased. It removes the variables that carry bias from the reasoning path entirely.

---

## How It Works

The pipeline operates in three stages:

**1. Ingestion & Grounded Search**
Candidates are ingested as structured profiles. The ReAct agent uses native `google_search` and `url_context` tools to cross-reference technical claims against live portfolio data — GitHub repos, published work, documented contributions.

**2. Mathematical Rubric Scoring**
Each candidate is evaluated against a weighted rubric enforced via Pydantic schema — no free-form reasoning, no subjective summaries:

```
core_stack_score      → 40% weight  (documented technical skills match)
architecture_score    → 30% weight  (system design and architectural patterns)
growth_impact_score   → 20% weight  (measurable delivery and scope)
contextual_score      → 10% weight  (domain fit and complementary signals)
```

The score is computed deterministically. `temperature=0.1` minimizes hallucination in quantitative outputs.

**3. DEI Compliance Enforcement**
Proxy variables — names, gender markers, specific university pedigree — are excluded from the system instruction before any scoring begins. `dei_compliance_verified` is a required boolean field in the output schema: the pipeline cannot return a result without confirming compliance.

---

## Repository Structure

```
AI-Executive-Portfolio/
├── src/
│   ├── engine.py              # GovernanceTalentEngine — core orchestration, Pydantic schemas, ReAct loop
│   └── utils/
│       └── data_generator.py  # PeopleAnalyticsDataGenerator — synthetic candidate profiles by tech cluster
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Layer | Technology | Role |
|---|---|---|
| AI Orchestration | Gemini 1.5 Pro + ReAct | Reasoning + grounded search |
| Validation | LLM-as-a-Judge + Pydantic v2 | Structured, schema-enforced output |
| Bias Guardrails | System instruction + DEI field | Proxy variable exclusion |
| Synthetic Data | PeopleAnalyticsDataGenerator | Privacy-safe stress testing |
| Runtime | Python 3.11+ | Pipeline execution |

---

## Why Synthetic Data

The `PeopleAnalyticsDataGenerator` produces candidate pools organized by technical cluster (`architecture_squad`, `data_engineering`, `fintech_backend`) with randomized but realistic stack combinations and experience ranges.

This lets the pipeline run full evaluation cycles without any real PII entering the system — a requirement I built in from day one, not an afterthought.

---

## Setup

```bash
git clone https://github.com/milenamelo26/AI-Executive-Portfolio.git
cd AI-Executive-Portfolio
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here
python src/engine.py
```

**requirements.txt**
```
google-genai>=1.0.0
pydantic>=2.0.0
faker>=19.0.0
```

---

## What This Demonstrates

This project exists at the intersection of two things most people treat as separate: deep HR domain knowledge and production AI engineering. The rubric weights came from 8 years of running real hiring processes. The architecture came from understanding that the only way to enforce DEI structurally is to make bias technically impossible — not to ask people to try harder.

---

*Built by [Milena Melo](https://www.linkedin.com/in/milemelo) — AI Solutions Architect & Domain Intelligence Designer*
