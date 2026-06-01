import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from evaluator import PromptEvaluator

console = Console()


def main():
    parser = argparse.ArgumentParser(description="LLM Prompt Quality Evaluator")
    parser.add_argument("--prompt", required=True, help="The prompt to evaluate")
    parser.add_argument("--output", required=True, help="The LLM output to evaluate")
    parser.add_argument("--judge", default="gemini", choices=["gemini", "openai"], help="Judge LLM to use")
    parser.add_argument("--threshold", type=float, default=0.75, help="Pass threshold (default: 0.75)")
    args = parser.parse_args()

    evaluator = PromptEvaluator(judge=args.judge, pass_threshold=args.threshold)

    console.print(Panel("[bold cyan]LLM Prompt Evaluator[/bold cyan]", subtitle=f"Judge: {args.judge.upper()}"))
    console.print(f"[bold]Prompt:[/bold] {args.prompt}")
    console.print(f"[bold]Output:[/bold] {args.output}\n")
    console.print("[yellow]Evaluating...[/yellow]")

    result = evaluator.evaluate(prompt=args.prompt, output=args.output)

    table = Table(title="Evaluation Scores", show_header=True, header_style="bold magenta")
    table.add_column("Dimension", style="cyan")
    table.add_column("Score", justify="right")

    for dim, score in result.scores.model_dump().items():
        color = "green" if score >= 0.75 else "yellow" if score >= 0.5 else "red"
        table.add_row(dim.capitalize(), f"[{color}]{score:.2f}[/{color}]")

    table.add_row("[bold]Overall[/bold]", f"[bold]{result.overall_score:.2f}[/bold]")
    console.print(table)

    verdict_color = "green" if result.verdict == "PASS" else "red"
    console.print(f"\nVerdict: [{verdict_color}][bold]{result.verdict}[/bold][/{verdict_color}]")
    if result.feedback:
        console.print(Panel(result.feedback, title="[bold]Feedback[/bold]", border_style="dim"))


if __name__ == "__main__":
    main()
