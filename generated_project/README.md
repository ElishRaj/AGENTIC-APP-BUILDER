# Todo List App

## Introduction

A simple, lightweight web application that lets you manage your daily tasks. This project demonstrates a clean separation of concerns using **HTML**, **CSS**, and **JavaScript** while persisting data locally with `localStorage`. It can also serve as a front‑end for a RESTful API (e.g., a FastAPI backend) if you wish to extend it.

## Installation

If you decide to run a Python backend alongside the front‑end, install the required packages with:

```bash
pip install -r requirements.txt
```

> **Note**: The front‑end itself does not require any Python packages; you can open `index.html` directly in a browser.

## Running

To start a FastAPI server (if you have one) that serves the API used by this UI, run:

```bash
uvicorn app.main:app --reload
```

The UI can then be opened from the `static` directory or served by the same FastAPI app.

## API Endpoints

Below are example endpoints that a typical Todo List API would expose. Adjust the URLs to match your actual implementation.

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET`    | `/tasks` | Retrieve all tasks |
| `POST`   | `/tasks` | Create a new task (JSON body: `{ "title": "Buy milk" }`) |
| `PUT`    | `/tasks/{id}` | Update a task (e.g., mark as completed) |
| `DELETE` | `/tasks/{id}` | Delete a specific task |
| `DELETE` | `/tasks/completed` | Delete all completed tasks |

### Example `curl` commands

```bash
# Get all tasks
curl -X GET http://localhost:8000/tasks

# Create a new task
curl -X POST http://localhost:8000/tasks \
     -H "Content-Type: application/json" \
     -d '{"title": "Buy milk"}'

# Mark a task as completed (id = 1)
curl -X PUT http://localhost:8000/tasks/1 \
     -H "Content-Type: application/json" \
     -d '{"completed": true}'

# Delete a task (id = 1)
curl -X DELETE http://localhost:8000/tasks/1

# Delete all completed tasks
curl -X DELETE http://localhost:8000/tasks/completed
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Tech Stack
- **HTML** – Structure of the application.
- **CSS** – Styling and responsive layout.
- **JavaScript** – State management, DOM manipulation, and persistence.

## Features
- Add new tasks.
- Mark tasks as complete/incomplete.
- Delete individual tasks.
- Filter tasks (All, Active, Completed).
- Keyboard shortcuts:
  - **Enter** – Add a new task.
  - **Escape** – Clear the input field.
  - **Ctrl + Backspace** – Delete all completed tasks.

## Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Open `index.html` in any modern web browser. No build step or server is required.

## Usage
- **Add a task**: Type your task into the input field at the top and press **Enter**.
- **Mark as complete**: Click the checkbox next to a task or press **Space** while the task is focused.
- **Delete a task**: Click the trash‑can icon on the right side of a task.
- **Filter tasks**: Use the filter buttons (All, Active, Completed) at the bottom to view specific groups of tasks.
- **Keyboard shortcuts**:
  - **Enter** – Adds the typed task.
  - **Escape** – Clears the input field.
  - **Ctrl + Backspace** – Removes all tasks that are marked as completed.

## Architecture Overview
The application consists of three core files:
- **`index.html`** – Provides the markup and basic layout of the Todo List.
- **`style.css`** – Contains all visual styling, ensuring the app looks clean and works across devices.
- **`script.js`** – Handles the application logic:
  - Manages the list of tasks in memory.
  - Updates the DOM to reflect the current state.
  - Persists tasks to `localStorage` so they survive page reloads.
  - Implements the filter functionality and keyboard shortcuts.

These files work together to deliver a fast, dependency‑free experience.

## Future Improvements
- Add drag‑and‑drop reordering of tasks.
- Implement user authentication to sync tasks across devices.
- Provide theme switching (light/dark mode).
- Add due dates and reminders.

## Screenshot
![Screenshot Placeholder](path/to/screenshot.png)
