# Cognitive Talent Alignment Engine (AI Studio Framework)

## Value Proposition
The **Cognitive Talent Alignment Engine** is an advanced, multi-agent AI framework designed to solve the semantic gap between highly complex job descriptions and unstructured professional profiles. By utilizing a hybrid approach of the **ReAct (Reasoning and Action)** pattern, Grounded Search, and an autonomous **LLM-as-a-Judge** validation layer, this engine removes cognitive bias and optimizes recruitment throughput for scale-ups and enterprise-level engineering organizations.

---

## Core AI Architecture & Multi-Tool Stack
The framework relies on a structured, agentic loop executed by Google GenAI models and configured within the **AI Studio Playground environment**:

1. **Ingestion & Normalization:** Vacancies and candidate profiles are ingested dynamically.
2. **ReAct Processing Loop:** The agent uses native tools (`Google Search`, `url_context`) to cross-reference technical requirements and parse raw portfolio structures live from the web.
3. **Code Execution Sandbox:** Runs isolation algorithms via Python code execution to compute data calibration metrics.
4. **LLM-as-a-Judge Validation:** A decoupled evaluation pipeline assesses alignment across technical vectors using strict mathematical weights while verifying DEI compliance.

---

## 📂 Repository Structure
* `src/engine.py`: Main orchestration engine configuring the Google GenAI SDK Client, system instructions, and Pydantic schemas.
* `src/utils/data_generator.py`: Enterprise-grade synthetic data generator using `Faker` to run stress tests and calibration benchmarks without compromising PII or real corporate metrics.

---

## ⚖️ Ethical Guardrails & DEI Compliance
* **Zero-Bias Filtering:** Evaluates candidates based strictly on documented technical merit, architectural output, and competency alignment.
* **Anonymous Parsing:** Disregards proxy variables (names, gender markers, age, specific university pedigree) from the reasoning path before computing scores.
