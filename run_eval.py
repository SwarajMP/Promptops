import argparse
import os
import json
from datetime import datetime
from rich.console import Console

from runner.ab_test import ABTestRunner
from runner.regression_guard import RegressionGuard
from reports.report_generator import ReportGenerator

console = Console()

def main():
    parser = argparse.ArgumentParser(description="PromptOps Eval CLI - Version, test, and evaluate AI conversational agents at scale.")
    parser.add_argument("--prompt-a", required=True, help="Path to baseline YAML prompt (e.g. prompts/v1_baseline.yaml)")
    parser.add_argument("--prompt-b", required=True, help="Path to candidate YAML prompt (e.g. prompts/v2_empathy_boost.yaml)")
    parser.add_argument("--output", required=True, help="Path to output HTML report (e.g. results/report.html)")
    parser.add_argument("--scenarios", default="scenarios/scenarios.json", help="Path to scenarios JSON")
    
    args = parser.parse_args()
    
    console.rule("[bold blue]PromptOps: Conversational AI Eval Framework[/bold blue]")
    
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[bold yellow]Warning:[/bold yellow] ANTHROPIC_API_KEY is not set. Running in mock mode.")
    
    # Run the A/B evaluation pipeline
    runner = ABTestRunner(args.scenarios, args.prompt_a, args.prompt_b)
    results = runner.run()
    
    # Save raw JSON logs for reproducibility
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    raw_out = f"results/eval_log_{timestamp}.json"
    with open(raw_out, "w") as f:
        json.dump(results, f, indent=2)
    console.print(f"\n[dim]Raw evaluation data saved to {raw_out}[/dim]")
        
    # Check for quantitative regressions against Baseline A
    guard = RegressionGuard(threshold=0.5)
    warnings = guard.check(results["summary"])
    
    if warnings:
        console.print("\n[bold red]Regression Alerts Triggered:[/bold red]")
        for w in warnings:
            console.print(f" ⚠️  [red]{w}[/red]")
    else:
        console.print("\n✅ [bold green]No significant regressions detected (>0.5 point drop).[/bold green]")
        
    # Generate the beautiful static HTML dashboard
    reporter = ReportGenerator()
    out_path = reporter.generate(results, warnings, args.output)
    
    console.print(f"\n🚀 [bold green]Evaluation complete! HTML Dashboard generated at:[/bold green] [underline]{os.path.abspath(out_path)}[/underline]")
    console.print("[dim]Open the HTML file in your browser to view the interactive dashboard.[/dim]")

if __name__ == "__main__":
    main()
