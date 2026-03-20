import os
import yaml
import re
import ollama

class BorrowerAgent:
    """Wrapper around Ollama API to simulate the borrower agent's response."""
    
    def __init__(self, prompt_path: str):
        with open(prompt_path, 'r') as f:
            self.prompt_data = yaml.safe_load(f)
        self.system_prompt = self.prompt_data.get('system_prompt', '')
        self.version = self.prompt_data.get('version', 'unknown')
        self.model = "llama3.2:latest"
            
    def generate_response(self, scenario: dict) -> str:
        context = scenario['context']
        user_message = scenario['borrower_opening_message']
        
        user_prompt = f"Context: {context}\n\nBorrower message: {user_message}\n\nPlease respond to the borrower."
            
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            raw_text = response['message']['content']
            return self._strip_thinking_tags(raw_text)
        except Exception as e:
            return f"Error connecting to Ollama API: {str(e)}"
            
    def _strip_thinking_tags(self, text: str) -> str:
        """Removes <thinking>...</thinking> tags used in CoT prompting."""
        cleaned = re.sub(r'<thinking>.*?</thinking>', '', text, flags=re.DOTALL)
        return cleaned.strip()
