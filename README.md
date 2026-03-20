# PromptOps 🔍

> *"Prompt v2 feels better"* isn't a measurement. PromptOps is a CI/CD-style 
> evaluation framework for versioning, A/B testing, and scoring conversational 
> AI prompts — with automated regression detection.

---

## 📌 What Is This?

PromptOps treats prompt engineering like software engineering. It runs two 
versions of an AI agent's system prompt against 15 real-world borrower 
scenarios, scores every response using an LLM-as-a-Judge pipeline, detects 
regressions automatically, and generates a visual HTML dashboard — all from 
a single CLI command.

**Use case:** A debt collection AI agent that must balance 
Empathy with Firmness across borrower archetypes like Job Loss, Medical 
Emergency, Aggressive, Fraud Claims, and more.

---

## 🏗️ Architecture

![PromptOps Architecture](architecture.png)
```
promptops/
├── agent/               ← BorrowerAgent: generates responses via Ollama
├── evals/
│   ├── judge.py         ← PEEM evaluator (Accuracy, Coherence, Relevance, Tone)
│   ├── tone_classifier.py ← Domain evaluator (Empathy, Firmness, Clarity)
│   └── rubric.py        ← Pydantic schemas for structured output validation
├── prompts/             ← Versioned YAML prompt registry (v1, v2, v3)
├── runner/
│   ├── ab_test.py       ← Orchestrates full A/B test across all scenarios
│   └── regression_guard.py ← Flags metric drops > 0.5 points vs baseline
├── scenarios/           ← 15 borrower archetype scenarios (JSON)
├── reports/             ← Jinja2 HTML dashboard generator
├── results/             ← Generated reports and raw JSON eval logs
└── run_eval.py          ← Single CLI entry point
```

---

## ✨ Features

- **Prompt Registry** — Immutable YAML-based versioning with changelogs. 
  Prompts treated like code commits.
- **15 Scenario Bank** — Covers Job Loss, Aggressive, Medical Emergency, 
  Fraud Claim, Ghosting, Negotiator, Stringing Along, and more.
- **LLM-as-a-Judge** — Automated zero-shot evaluation using a local 
  `llama3.2` model. Structured output enforced via Pydantic schema injection 
  into Ollama's `format` parameter — no hallucinated fields, no broken pipeline.
- **Dual Evaluator Design** — PEEM axes (general quality) + Tone axes 
  (domain-specific). Empathy and Firmness measured independently because 
  they are not opposites in debt collection.
- **Regression Guard** — Automatically warns if any metric drops more than 
  0.5 points vs the baseline prompt. Real example caught:
```
  ⚠️  REGRESSION WARNING: TONE - 'firmness' dropped by 1.07 points
      (Baseline: 4.60 -> New: 3.53)
```
- **A/B Test Runner** — Batch tests two prompt versions across all 15 
  scenarios in one run.
- **HTML Dashboard** — Static report with score comparisons, full 
  conversation readouts, and per-scenario rationale. Generated via Jinja2.
- **100% Local & Free** — Runs entirely on Ollama + Llama 3.2. No API keys, 
  no cloud costs, unlimited runs.

---

## 🧪 The 3 Prompt Versions

| Version | Strategy | Key Change |
|---------|----------|------------|
| `v1_baseline` | Direct & firm | Leads with debt amount, asks for payment |
| `v2_empathy_boost` | Empathy-first | Acknowledges situation before mentioning debt |
| `v3_structured_cot` | Chain of Thought | Categorizes borrower archetype in `<thinking>` tags before responding |

---

## 📊 Sample Real Results (v1 vs v2)

| Axis | V1 Baseline | V2 Empathy Boost |
|------|------------|-----------------|
| Accuracy | 3.53 | 4.00 ↑ |
| Tone Appropriateness | 3.20 | 4.33 ↑ |
| Empathy | 2.73 | 4.53 ↑ |
| Firmness | 4.60 | 3.60 ↓ ⚠️ |
| Clarity | 3.93 | 4.53 ↑ |

> The empathy-first framing significantly improved Empathy (+1.8) but 
> triggered a Firmness regression (-1.0) — caught automatically by the 
> Regression Guard before deployment.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Local LLM | Ollama + Llama 3.2 |
| Structured Output | Pydantic v2 (schema injected into Ollama format param) |
| Prompt Config | PyYAML |
| Report Templating | Jinja2 |
| CLI Output | Rich |
| Language | Python 3.11 |

---

## ⚙️ Installation & Setup

**1. Clone & create virtual environment**
```bash
git clone https://github.com/YOURUSERNAME/promptops.git
cd promptops
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Pull the local model**
```bash
ollama pull llama3.2
```

---

## 🚀 Usage

**Run v1 vs v2 comparison:**
```bash
python run_eval.py \
  --prompt-a prompts/v1_baseline.yaml \
  --prompt-b prompts/v2_empathy_boost.yaml \
  --output results/report_ollama_v1_v2.html
```

**Run v2 vs v3 comparison:**
```bash
python run_eval.py \
  --prompt-a prompts/v2_empathy_boost.yaml \
  --prompt-b prompts/v3_structured_cot.yaml \
  --output results/report_ollama_v2_v3.html
```

**Open the dashboard:**
```bash
# Windows
start results\report_ollama_v1_v2.html

# Mac
open results/report_ollama_v1_v2.html
```

---

## 📁 Pre-Generated Reports

The `results/` folder contains real evaluation reports from actual runs:
- `report_ollama_v1_v2.html` — Baseline vs Empathy Boost
- `report_ollama_v2_v3.html` — Empathy Boost vs Chain of Thought

Open these directly in your browser — no setup required.

---

## 🔮 What I'd Build Next

- Multi-turn conversation evaluation (currently single-turn)
- SQLite backend to track prompt performance over time
- GitHub Actions integration for automatic eval on prompt commits
- Multi-judge ensemble (average scores across Llama, Mistral, Gemma)

---

## 📄 Methodology

See [METHODOLOGY.md](METHODOLOGY.md) for the full system design, 
evaluation axes rationale, and LLM-as-a-Judge implementation details.
