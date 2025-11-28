# Simple To-Do List App (Python)

A lightweight, terminal-based **To-Do List Application** built with pure Python. No external dependencies required!

Your tasks are automatically saved to a `tasks.json` file and persist between sessions.

## Features

- Add new tasks  
- View all tasks with status  
- Mark tasks as completed  
- Delete tasks  
- Auto-save tasks to `tasks.json`  
- Simple and fast – runs in any terminal  

## Preview
==== To-Do App ====

Add Task
View Tasks
Mark Task Completed
Delete Task
Exit

Your Tasks:

Finish Python project - Pending
Buy groceries - Done
Call mom - Pending

text## Requirements

- Python 3.6 or higher

No additional packages needed!

## How to Run

1. Save the script as `todo.py`
2. Open terminal in the folder
3. Run:

```bash
python todo.py
Project Structure
text.
├── todo.py          # Main application
├── tasks.json       # Auto-generated (stores your tasks)
└── README.md        # This file
Warning: Do not delete tasks.json unless you want to reset all tasks!
Example tasks.json
JSON[
    {
        "title": "Learn Python",
        "completed": true
    },
    {
        "title": "Build a to-do app",
        "
