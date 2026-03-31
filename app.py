import json
import os
import sys
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# Initialize Rich console for beautiful output
console = Console()
DB_FILE = "tasks.json"

# --- Database Helpers ---
def init_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump([], f)

def get_tasks():
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DB_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# --- Logic Implementation ---

def add_task(description):
    init_db()
    tasks = get_tasks()
    new_id = tasks[-1]["id"] + 1 if tasks else 1
    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "updatedAt": datetime.now().isoformat()
    }
    tasks.append(new_task)
    save_tasks(tasks)
    console.print(f"[bold green]Task added successfully (ID: {new_id})[/bold green]")

def update_task(task_id, new_text):
    tasks = get_tasks()
    for t in tasks:
        if t["id"] == int(task_id):
            t["description"] = new_text
            t["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            console.print(f"[bold blue]Task {task_id} updated.[/bold blue]")
            return
    console.print("[bold red]Task not found.[/bold red]")

def delete_task(task_id):
    tasks = get_tasks()
    new_tasks = [t for t in tasks if t["id"] != int(task_id)]
    save_tasks(new_tasks)
    console.print(f"[bold red]Task {task_id} deleted.[/bold red]")

def mark_status(task_id, status):
    tasks = get_tasks()
    for t in tasks:
        if t["id"] == int(task_id):
            t["status"] = status
            t["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            console.print(f"[bold magenta]Task {task_id} marked as {status}.[/bold magenta]")
            return
    console.print("[bold red]Task not found.[/bold red]")

def list_tasks(status_filter=None):
    init_db()
    tasks = get_tasks()
    
    if status_filter:
        tasks = [t for t in tasks if t["status"] == status_filter]

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    # Using Rich Table for a professional look
    table = Table(title="Task List", border_style="cyan")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Status", width=12)
    table.add_column("Description")

    for t in tasks:
        status_icon = "✅" if t["status"] == "done" else "⏳" if t["status"] == "in-progress" else "☐"
        table.add_row(str(t["id"]), f"{status_icon} {t['status']}", t["description"])

    console.print(table)

# --- Argument Parsing ---

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        console.print(Panel("[bold cyan]Task CLI[/bold cyan]\nUse 'add', 'list', 'update', or 'mark' commands."))
        sys.exit()

    cmd = args[0]

    try:
        if cmd == "add":
            add_task(args[1])
        elif cmd == "update":
            update_task(args[1], args[2])
        elif cmd == "delete":
            delete_task(args[1])
        elif cmd == "mark-in-progress":
            mark_status(args[1], "in-progress")
        elif cmd == "mark-done":
            mark_status(args[1], "done")
        elif cmd == "list":
            status = args[1] if len(args) > 1 else None
            list_tasks(status)
    except IndexError:
        console.print("[bold red]Error:[/] Missing arguments for this command.")