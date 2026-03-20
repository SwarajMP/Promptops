# System Design & Methodology

PromptOps is intentionally designed around evaluating *specific behaviors* rather than generic LLM scores. Below is the methodology guiding the prompt engineering and the evaluation systems.

## Domain-Specific Tone Decomposition
Generic LLM evaluators might look at "politeness." But in debt collection, politeness isn't enough. Our `tone_classifier.py` strictly forces evaluation across three axes:
- **Empathy:** Does the agent act compassionate towards hardship?
- **Firmness:** Does the agent ensure the borrower knows action is still required?
- **Clarity:** Is it free of confusing financial jargon?

By pulling these three axes apart, we recognize that Firmness and Empathy *are not mutually exclusive*. A good Prompt should maximize both, rather than sliding along a single "Nice vs Mean" spectrum.

## LLM-as-a-Judge Design
We employ an LLM-as-a-judge system using an adapted **PEEM (Prompt Engineering & Eval Methodology)** rubric:
- **Accuracy:** The agent cannot invent policies.
- **Coherence:** The conversational flow must feel natural over multiple turns.
- **Relevance:** The agent must address the exact concern (e.g., job loss vs technical issue).
- **Tone Appropriateness:** The overall stylistic feel based on the Borrower's Archetype.

**Implementation detail:** The Judge logic (`evals/judge.py` and `evals/tone_classifier.py`) leverages Ollama's `format` parameter to force JSON generation conforming strictly to rigid Pydantic schemas. This ensures no hallucinatory text breaks the pipeline tracking, running entirely locally.

## Scenario-Driven Development
The `scenarios.json` file is a core engineering artifact mapped exactly to borrower archetypes: *Aggressive*, *Cooperative Hardship*, *Confused*, *Ghosting*. 
Evaluating broad prompts over distinct archetypes acts as a unit test for AI. If a prompt achieves high Firmness but routinely causes friction on the *Confused* archetype, our A/B runner exposes that edge-case before it reaches production.

## Why Explicit Regression Guards?
Observability without actionable thresholds is just noise. `regression_guard.py` institutes a hard quantitative policy: if any specific semantic axis drops by `0.5` points against the baseline prompt, the pipeline flags a warning. This treats prompt variations as actual code regressions, bringing standard software engineering disciplines to LLM behavior.
