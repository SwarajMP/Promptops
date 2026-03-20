import os
from jinja2 import Environment, FileSystemLoader

class ReportGenerator:
    """Generates an HTML dashboard from A/B test results."""
    
    def __init__(self, template_dir: str = None):
        if template_dir is None:
            template_dir = os.path.join(os.path.dirname(__file__), 'templates')
        self.env = Environment(loader=FileSystemLoader(template_dir))
        
    def generate(self, results: dict, warnings: list, output_path: str):
        template = self.env.get_template('report.html')
        
        # Render the template with our data
        html_out = template.render(
            metadata=results.get("metadata", {}),
            summary=results.get("summary", {}),
            scenarios=results.get("scenarios", []),
            warnings=warnings
        )
        
        # Ensure output dict exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_out)
            
        return output_path
