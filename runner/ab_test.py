import json
from agent.borrower_agent import BorrowerAgent
from evals.tone_classifier import ToneClassifier
from evals.judge import Judge
from rich.console import Console

console = Console()

class ABTestRunner:
    """Runs a full batch A/B test between two prompt versions across scenarios."""
    
    def __init__(self, scenarios_path: str, prompt_a_path: str, prompt_b_path: str):
        with open(scenarios_path, 'r') as f:
            self.scenarios = json.load(f)
            
        self.agent_a = BorrowerAgent(prompt_a_path)
        self.agent_b = BorrowerAgent(prompt_b_path)
        self.tone_classifier = ToneClassifier()
        self.judge = Judge()
        
    def run(self) -> dict:
        results = {
            "metadata": {
                "prompt_a": self.agent_a.prompt_data,
                "prompt_b": self.agent_b.prompt_data,
                "total_scenarios": len(self.scenarios)
            },
            "scenarios": [],
            "summary": {
                "prompt_a": {"peem": {}, "tone": {}},
                "prompt_b": {"peem": {}, "tone": {}}
            }
        }
        
        scores_a = {"peem": {"accuracy": [], "coherence": [], "relevance": [], "tone_appropriateness": []},
                    "tone": {"empathy": [], "firmness": [], "clarity": []}}
        scores_b = {"peem": {"accuracy": [], "coherence": [], "relevance": [], "tone_appropriateness": []},
                    "tone": {"empathy": [], "firmness": [], "clarity": []}}

        with console.status("[bold green]Running A/B test evaluation pipeline...") as status:
            for i, sc in enumerate(self.scenarios):
                console.log(f"Processing Scenario {i+1}/{len(self.scenarios)}: {sc['id']}")
                
                resp_a = self.agent_a.generate_response(sc)
                resp_b = self.agent_b.generate_response(sc)
                
                tone_a = self.tone_classifier.evaluate(sc, resp_a)
                peem_a = self.judge.evaluate(sc, resp_a)
                
                tone_b = self.tone_classifier.evaluate(sc, resp_b)
                peem_b = self.judge.evaluate(sc, resp_b)
                
                # Exclude error payloads from averages
                if "error" not in peem_a and "error" not in peem_b:
                    for axis in scores_a["peem"]:
                        scores_a["peem"][axis].append(peem_a[axis]["score"])
                        scores_b["peem"][axis].append(peem_b[axis]["score"])
                        
                if "error" not in tone_a and "error" not in tone_b:
                    for axis in scores_a["tone"]:
                        scores_a["tone"][axis].append(tone_a[axis]["score"])
                        scores_b["tone"][axis].append(tone_b[axis]["score"])
                
                results["scenarios"].append({
                    "scenario": sc,
                    "a": {"response": resp_a, "tone": tone_a, "peem": peem_a},
                    "b": {"response": resp_b, "tone": tone_b, "peem": peem_b}
                })
            
        # Calculate means
        for category in ["peem", "tone"]:
            for axis in scores_a[category]:
                vals_a = scores_a[category][axis]
                vals_b = scores_b[category][axis]
                results["summary"]["prompt_a"][category][axis] = sum(vals_a)/len(vals_a) if vals_a else 0.0
                results["summary"]["prompt_b"][category][axis] = sum(vals_b)/len(vals_b) if vals_b else 0.0
                
        return results
