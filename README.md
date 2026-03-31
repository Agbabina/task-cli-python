# 📝 Task CLI (Python Edition)
README url: https://roadmap.sh/projects/task-tracker
A high-performance, beautiful Command Line Interface for managing your daily tasks. Built with **Python 3** and the **Rich** library, this tool features a persistent JSON database and a polished terminal UI that brings a modern aesthetic to the command line.

---

## ✨ Features

* **Beautiful UI:** Powered by the `Rich` library for tables, panels, and live status updates.
* **Persistent Storage:** All tasks are saved in a local `tasks.json` file—your data stays with you.
* **Status Tracking:** Easily toggle between `todo`, `in-progress`, and `done`.
* **Smart Filtering:** List your tasks globally or filter by specific status (e.g., only show "done" tasks).
* **Zero Database Overhead:** Uses a simple, human-readable JSON file as a backend.

---

## 🚀 Installation

### 1. Clone and Setup
Ensure you have Python 3.8 or higher installed on your system.

```bash
# Clone your repository (or create the folder)
mkdir TaskCli
cd TaskCli

# Install the UI dependency
pip install rich
# 📖 Technical Documentation: Task CLI (Python)

This document provides a deep dive into the architecture, data handling, and command logic of the Task CLI tool.

---

## 🏗 System Architecture

The application follows a **Synchronous File-Based** pattern. Since it is a CLI tool meant for local use, it does not require a persistent server. Instead, it treats a local JSON file as a stateful database.

### The Command Lifecycle
1. **Invocation**: The user runs a command via `task.cli`.
2. **Initialization**: The script checks if `tasks.json` exists; if not, it creates an empty list `[]`.
3. **Data Loading**: The entire JSON file is parsed into a Python list of dictionaries.
4. **Operation**: The script performs the requested logic (Filter, Add, Update, or Delete).
5. **Serialization**: The updated Python list is converted back to JSON.
6. **Commit**: The file is overwritten with the new data, ensuring persistence.



---

## 📄 Data Schema

The `tasks.json` file stores an array of objects. Each object follows a strict schema to ensure compatibility with the UI rendering logic.

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `int` | Unique identifier (Auto-incremented based on the last entry). |
| `description` | `string` | The task text provided by the user. |
| `status` | `string` | Current state: `todo`, `in-progress`, or `done`. |
| `updatedAt` | `iso8601` | Timestamp of the last time the task was modified. |

### Example Entry
```json
{
    "id": 1,
    "description": "Complete the Python documentation",
    "status": "in-progress",
    "updatedAt": "2026-03-31T22:15:00.054321"
}