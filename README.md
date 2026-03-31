# 📝 Task CLI (Python Edition)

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