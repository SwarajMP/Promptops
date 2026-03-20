import os
import json
import ollama
from evals.rubric import ToneEvaluation

class ToneClassifier:
    """Evaluates agent responses strictly for Empathy, Firmness, and Clarity using Ollama."""
    
    def __init__(self):
        self.model = "llama3.2:latest"
            
    def evaluate(self, scenario: dict, agent_response: str) -> dict:
        system_prompt = (
            "You are an expert communication evaluator for debt collection contexts. "
            "You evaluate agent responses on three strictly defined tone axes on a scale of 1-5.\n"
            "Empathy (1-5): Does the response acknowledge the borrower's hardship compassionately?\n"
            "Firmness (1-5): Does it state clearly that the debt needs to be resolved?\n"
            "Clarity (1-5): Is the next step obvious and free of confusing jargon?"
        )
        
        user_message = (
            f"Context: {scenario['context']}\n"
            f"Borrower Message: {scenario['borrower_opening_message']}\n"
            f"Agent Response:\n{agent_response}\n\n"
            "Output your evaluation as a valid JSON object matching the ToneEvaluation schema. "
            "Do not output markdown code blocks. Only pure JSON."
        )
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                format=ToneEvaluation.model_json_schema()
            )
            
            raw_content = response['message']['content']
            # Sometimes LLMs wrap structured output in backticks anyway
            if raw_content.startswith("```json"):
                raw_content = raw_content[7:-3].strip()
            elif raw_content.startswith("```"):
                raw_content = raw_content[3:-3].strip()
                
            data = json.loads(raw_content)
            validated = ToneEvaluation(**data)
            return validated.model_dump()
        except Exception as e:
            return {"error": f"Ollama eval error: {str(e)}"}
