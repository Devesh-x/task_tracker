
## How to Run

Make sure you have Python 3 installed

Navigate into the project folder first:

```
cd task_tracker
```

Then run commands using:

```
python main.py <command> [arguments]
```

---

## Features Implemented

- **Add tasks** — provide a title and an optional description
- **List tasks** — view all tasks in a formatted table with ID, title, status, and description
- **Mark complete** — update a task's status to Completed using its ID
- **Delete tasks** — remove a task permanently by ID
- **Persistent storage** — all tasks are saved in `tasks.json` automatically
- **Due dates (Bonus)** — tasks can have an optional due date in `YYYY-MM-DD` format
- **Sort by due date (Bonus)** — list tasks sorted by their due date using `--sort-due`

---

## Usage Examples

```bash
# Add a task (title only)
python main.py add "Buy groceries"

# Add a task with description and due date
python main.py add "Submit report" --desc "Q4 financial report" --due 2025-12-31

# List all tasks
python main.py list

# List tasks sorted by due date
python main.py list --sort-due

# Mark task with ID 1 as completed
python main.py done 1

# Delete task with ID 2
python main.py delete 2

# Show help
python main.py help
```

---


## How Data is Stored

Each task in `tasks.json` looks like this:

```json
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": "Pending",
    "created_at": "2025-06-01 10:30",
    "due_date": "2025-06-05"
}
```

The `due_date` field is only present if one was provided when adding the task.

---

## Challenges Faced

- Handling deleted tasks after a task is deleted the IDs don't reset, so a new task always gets `max_id + 1`. This avoids any ID conflicts.
- Making list display readable when descriptions are long so i cut them set a limit of 22 char

