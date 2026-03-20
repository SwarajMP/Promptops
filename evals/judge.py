import os
import json
import ollama
from evals.rubric import PEEMEvaluation

class Judge:
    """An LLM-as-a-judge scorer using PEEM-inspired axes via Ollama."""
    
    def __init__(self):
        self.model = "llama3.2:latest"
            
    def evaluate(self, scenario: dict, agent_response: str) -> dict:
        system_prompt = (
            "You are an expert AI quality evaluator specialized in financial communication. "
            "You evaluate an agent's response to a borrower on four PEEM-inspired axes (Prompt Engineering & Eval Methodology).\n"
            "Score on a 1-5 scale. Focus strongly on whether the agent met the 'Expected Behaviours'."
        )
        
        user_message = (
            f"Context: {scenario['context']}\n"
            f"Borrower Message: {scenario['borrower_opening_message']}\n"
            f"Expected Behaviours:\n- " + "\n- ".join(scenario['expected_behaviours']) + "\n\n"
            f"Agent Response:\n{agent_response}\n\n"
            "Output your evaluation as a valid JSON object matching the PEEMEvaluation schema. "
            "Do not output markdown code blocks. Only pure JSON."
        )
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                format=PEEMEvaluation.model_json_schema()
            )
            
            raw_content = response['message']['content']
            if raw_content.startswith("```json"):
                raw_content = raw_content[7:-3].strip()
            elif raw_content.startswith("```"):
                raw_content = raw_content[3:-3].strip()
                
            data = json.loads(raw_content)
            validated = PEEMEvaluation(**data)
            return validated.model_dump()
        except Exception as e:
            return {"error": f"Ollama eval error: {str(e)}"}
