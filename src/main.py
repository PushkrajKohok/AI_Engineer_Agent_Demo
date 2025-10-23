from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from .agent import LangToolsAgent

console = Console()

BANNER = """[bold cyan]
╔══════════════════════════════════════════════╗
║      LangChain Tools CLI Agent (OpenRouter)  ║
╚══════════════════════════════════════════════╝
[/bold cyan]
Type 'exit' or Ctrl+C to quit.
"""

def main():
    console.print(Panel(BANNER, border_style="cyan"))
    agent = LangToolsAgent()

    while True:
        try:
            user = console.input("[bold green]You:[/bold green] ").strip()
            if not user:
                continue
            if user.lower() in {"exit", "quit", ":q"}:
                console.print("[bold yellow]Goodbye![/bold yellow]")
                break

            reply = agent.run(user)
            console.print(Panel(Markdown(reply), border_style="magenta"))

        except KeyboardInterrupt:
            console.print("\n[bold yellow]Interrupted. Bye![/bold yellow]")
            break
        except EOFError:
            console.print("\n[bold yellow]EOF. Bye![/bold yellow]")
            break
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
