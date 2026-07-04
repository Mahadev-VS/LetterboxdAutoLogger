import atexit
import time

from ui_adapter import UIAdapter
from rich.align import Align
from rich import box
from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.progress import BarColumn, Progress, TextColumn
from rich.table import Table
from rich.text import Text


APP_VERSION = "1.0.0"
console = Console()
_panel_start_time = None
_live = None
_live_registered = False
_dashboard_state = {
    "index": 0,
    "total": 0,
    "title": "",
    "year": "",
    "search_method": "Slug",
    "url": " ",
    "status": "🔍 Searching",
    "failures": 0,
}


def _elapsed_time():
    global _panel_start_time

    if _panel_start_time is None:
        _panel_start_time = time.time()

    elapsed = int(time.time() - _panel_start_time)
    hours = elapsed // 3600
    minutes = (elapsed % 3600) // 60
    seconds = elapsed % 60

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _header():
    header = Text()
    header.append("🎬 Letterboxd Auto Logger", style="bold green")
    header.append(f"\nVersion {APP_VERSION}", style="cyan")

    return Panel(
        Align.center(header),
        box=box.ROUNDED,
        border_style="bright_green",
        padding=(1, 2),
    )


def _status_style(status):
    if status.startswith("✅"):
        return "green"
    if status.startswith("🎬"):
        return "bright_magenta"
    if status.startswith("❌"):
        return "red"
    if status.startswith("🔍"):
        return "yellow"

    return "white"


def _dashboard():
    progress = Progress(
        BarColumn(
            bar_width=40,
            complete_style="cyan",
            finished_style="green",
            pulse_style="cyan",
        ),
        TextColumn("[bold yellow]{task.completed} / {task.total}[/bold yellow]"),
        expand=False,
    )
    progress.add_task(
        "",
        total=_dashboard_state["total"],
        completed=_dashboard_state["index"],
    )

    details = Table.grid(padding=(0, 2))
    details.add_column(width=18, justify="right", style="bold white")
    details.add_column()
    details.add_row("🎞  Movie", f"[bold cyan]{_dashboard_state['title']}[/bold cyan]")
    details.add_row("📅  Year", f"[white]{_dashboard_state['year']}[/white]")
    details.add_row(
        "🌐 URL",
        f"[blue]{_dashboard_state['url']}[/blue]"
    )
    details.add_row("📊  Progress", progress)
    details.add_row("🔎  Search", f"[bright_blue]{_dashboard_state['search_method']}[/bright_blue]")
    details.add_row(
        "🧭  Status",
        f"[{_status_style(_dashboard_state['status'])}]{_dashboard_state['status']}[/{_status_style(_dashboard_state['status'])}]",
    )
    details.add_row("⚠️  Failures", f"[red]{_dashboard_state['failures']}[/red]")
    details.add_row("⏱  Elapsed", f"[bright_black]{_elapsed_time()}[/bright_black]")
    details.add_row(
        "🐞 DEBUG",
        str(_dashboard_state)
    )

    return Panel(
        details,
        title="[bold green]🎬 Current Movie[/bold green]",
        box=box.ROUNDED,
        border_style="bright_blue",
        padding=(1, 2),
    )

class RichUI(UIAdapter):

    def __init__(self):
        pass

class _Dashboard:
    def __rich_console__(self, console, options):
        yield Group(_header(), _dashboard())


def stop_dashboard():
    global _live

    if _live is not None:
        _live.stop()
        _live = None


def _ensure_live():
    global _live, _live_registered

    if _live is None:
        _live = Live(_Dashboard(), console=console, refresh_per_second=4)
        _live.start()

    if not _live_registered:
        atexit.register(stop_dashboard)
        _live_registered = True


def _refresh_dashboard():
    if _live:
        _live.update(_Dashboard(), refresh=True)
        
def show_movie(index, total, title, year, search_method="Slug", status="🔍 Searching", ):
    _dashboard_state.update(
        {
            "index": index,
            "total": total,
            "title": title,
            "year": year,
            "search_method": search_method,
            "status": status,
            
        }
    )

    _ensure_live()
    _refresh_dashboard()

def show_url(url):
    _dashboard_state["url"] = url

    _refresh_dashboard()

def show_correct_movie():
    _dashboard_state["status"] = "✅ Correct Movie"

    _refresh_dashboard()


def show_found_correct_movie():
    _dashboard_state["status"] = "✅ Found Correct Movie"

    _refresh_dashboard()


def show_already_watched():
    _dashboard_state["status"] = "✅ Already Watched"

    _refresh_dashboard()


def show_marked_watched():
    _dashboard_state["status"] = "🎬 Marked Watched"

    _refresh_dashboard()


def show_watch_failed():
    _dashboard_state["status"] = "❌ Failed"

    _refresh_dashboard()

def show_slug_failed():
    _dashboard_state["search_method"] = "Slug"
    _dashboard_state["status"] = "❌ Slug Failed"

    _refresh_dashboard()

def show_searching_title():
    _dashboard_state["search_method"] = "Title Search"
    _dashboard_state["status"] = "🔍 Searching"

    _refresh_dashboard()

def show_searching_year():
    _dashboard_state["search_method"] = "Title + Year Search"
    _dashboard_state["status"] = "🔍 Searching"

    _refresh_dashboard()

    

def show_no_search_results():
    _dashboard_state["status"] = "❌ No Search Results"

    _refresh_dashboard()

def show_no_search_results_year():
    _dashboard_state["status"] = "❌ No Search Results (Year)"

    _refresh_dashboard()


def show_movie_not_found():
    _dashboard_state["status"] = "❌ Movie Not Found"

    _refresh_dashboard()

def increment_failures():
    _dashboard_state["failures"] += 1

    _refresh_dashboard()

def show_error(title, year, error):
    _dashboard_state["status"] = "❌ Error"

    _refresh_dashboard()

    console.print(f"[red]{error}[/red]")

def show_loaded_movies(count):
    console.print(f"Loaded {count} movies")


def show_resume_progress(start):
    console.print(f"Starting from movie #{start}")


def show_brave_detected():
    console.print("✅ Brave debugging detected.")


def show_connected():
    console.print("Connected to Brave!")


def show_summary(progress, hours, minutes, seconds):
    stop_dashboard()
    console.print("\n" + "=" * 60)
    console.print("Import completed!")
    console.print(f"Progress saved at movie #{progress}")
    console.print(f"Time elapsed: {hours:02d}:{minutes:02d}:{seconds:02d}")
    console.print("Check failed_movies.csv for any failures.")
    console.print("=" * 60)
