class RegressionGuard:
    """Checks for performance regressions in prompt evaluation aggregates."""
    
    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold
        
    def check(self, summary_data: dict) -> list:
        """Returns a list of warning strings if any metric dropped by > threshold."""
        warnings = []
        
        a_data = summary_data["prompt_a"]
        b_data = summary_data["prompt_b"]
        
        for category in ["peem", "tone"]:
            for axis, a_score in a_data[category].items():
                b_score = b_data[category].get(axis, 0.0)
                diff = a_score - b_score
                
                if diff >= self.threshold:
                    warnings.append(
                        f"REGRESSION WARNING: {category.upper()} - '{axis}' dropped by {diff:.2f} points "
                        f"(Baseline: {a_score:.2f} -> New: {b_score:.2f})"
                    )
        return warnings
