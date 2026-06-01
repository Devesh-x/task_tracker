from storage import load_tasks, save_tasks
from datetime import datetime


def generate_id(tasks):
    # find the highest existing id nd we just return a above
    if not tasks:
        return 1
    max_id = max(t["id"] for t in tasks)
    return max_id + 1


def add_task(title, description="", due_date=None):
    tasks = load_tasks()

    title = title.strip()
    if not title:
        print("Error: task title cannot be empty.")
        return

    new_task = {
        "id": generate_id(tasks),
        "title": title,
        "description": description.strip(),
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    if due_date:
        # checking due date format
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            new_task["due_date"] = due_date
        except ValueError:
            print("Warning: invalid date format. Use YYYY-MM-DD. Saving task without due date.")

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {new_task['id']})")


def list_tasks(sort_by_due=False):
    tasks = load_tasks()

    if not tasks:
        print("No tasks found. Start by adding one!")
        return

    if sort_by_due:
        # sorting here we put task iwth no due adte to bottom
        has_due = [t for t in tasks if t.get("due_date")]
        no_due = [t for t in tasks if not t.get("due_date")]
        has_due.sort(key=lambda t: t["due_date"])
        tasks = has_due + no_due

    print("\n" + "=" * 80)
    print(f"{'ID':<5} {'Title':<20} {'Status':<12} {'Due Date':<12} Description")
    print("=" * 80)

    for task in tasks:
        due = task.get("due_date", "-")
        desc = task.get("description") or "-"
        # cut the long descrp if its to long and shows ...
        if len(desc) > 25:
            desc = desc[:22] + "..."
        status = task["status"]
        print(f"{task['id']:<5} {task['title']:<20} {status:<12} {due:<12} {desc}") #for aling

    print("=" * 80)
    print(f"Total: {len(tasks)} task(s)\n")


def mark_complete(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Completed":
                print(f"Task {task_id} is already marked as completed.")
                return
            task["status"] = "Completed"
            save_tasks(tasks)
            print(f"Task {task_id} marked as completed.")
            return

    print(f"Error: no task found with ID {task_id}.")


def delete_task(task_id):
    tasks = load_tasks()

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"Deleted task: \"{removed['title']}\" (ID: {task_id})")
            return

    print(f"Error: no task found with ID {task_id}.")
