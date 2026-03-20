# PromptOps

> AI agents that communicate with borrowers need to balance empathy with firmness — and *"prompt v2 feels better"* isn't a measurement. PromptOps is a structured framework for versioning, testing, and evaluating conversational AI prompts at scale.

PromptOps acts as a targeted CI/CD-style pipeline for LLM prompt engineering, specifically tuned for conversational debt collection and financial wellness. It executes simulated borrower interactions against different prompt versions, strictly evaluating agent responses on domain-specific axes (Empathy, Firmness, Clarity) and general quality heuristics (Accuracy, Coherence, Relevance, Tone).

## Features
- **Prompt Registry:** Immutable YAML-based prompt versioning with explicit changelogs.
- **Scenario Simulation Engine:** Wraps the local `ollama` SDK to simulate borrower conversations across 15+ highly tuned archetype scenarios (Job Loss, Aggressive, Fraud Claims, etc.).
- **LLM-as-a-Judge Eval Pipeline:** Automates zero-shot agent evaluation. The Judge reads both context and Agent Output, strictly grading on standard and domain heuristics, leveraging local `llama3.2` models for structured JSON output parsing.
- **Regression Guard:** Fails/warns intelligently if a new prompt version causes an average performance drop of `> 0.5` points on any individual axis compared to the baseline prompt.
- **A/B Testing Runner:** Batch-tests two prompt states (Agent A vs Agent B) across all scenarios instantly.
- **Interactive Dashboard:** Generates a stunning static HTML comparison report out-of-the-box using Jinja2 and raw CSS, featuring diffs, score distributions, and exact conversation readouts.

## Installation & Setup

1. **Clone & Environment Setup**
```bash
python -m venv venv
# Windows: venv\\Scripts\\activate | Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

2. **Local Model Setup**
PromptOps now runs entirely locally using Ollama. Ensure you have Ollama installed and the `llama3.2` model pulled:
```bash
ollama pull llama3.2
```

## Usage

Run a complete A/B evaluation by supplying a baseline prompt and a candidate prompt via the CLI entry point.

```bash
python run_eval.py \
    --prompt-a prompts/v1_baseline.yaml \
    --prompt-b prompts/v2_empathy_boost.yaml \
    --output results/report_ollama_v1_v2.html
```

One command. One complete evaluation pipeline. One dashboard.

After execution, simply open the generated HTML file in your browser:
```bash
start results/report_ollama_v1_v2.html  # Windows format
```

## Structure
- `prompts/`: Versioned yaml descriptions of agent minds.
- `scenarios/`: Ground-truth bank of conversation starters and archetypes.
- `agent/`: API wrapper to simulate inference inside scenarios.
- `evals/`: Evaluator classes mapping LLM Judge grading to deterministic Python schemas (`judge.py`, `tone_classifier.py`, `rubric.py`).
- `runner/`: Orchestration code performing A/B tracking and regression locking.
- `reports/`: HTML rendering engine cleanly outputting final proof.
