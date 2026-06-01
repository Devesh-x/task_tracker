import sys
from task_manager import add_task, list_tasks, mark_complete, delete_task


def print_help():
    print("""
Task Tracker CLI - Help
-----------------------

Commands:
  add <title> [--desc <description>] [--due <YYYY-MM-DD>]
        Add a new task

  list [--sort-due]
        List all tasks. Use --sort-due to sort

  done <task_id>
        Mark a task as completed

  delete <task_id>
        Delete a task

  help
        Show this help list

""")


def parse_add_args(args):
    # pull out title, then look for optional --desc and --due flags
    if not args:
        print("Error: please provide a task title.")
        return

    title = args[0]
    description = ""
    due_date = None

    i = 1
    while i < len(args):
        if args[i] == "--desc" and i + 1 < len(args):
            description = args[i + 1]
            i += 2
        elif args[i] == "--due" and i + 1 < len(args):
            due_date = args[i + 1]
            i += 2
        else:
            i += 1

    add_task(title, description, due_date)


def main():
    args = sys.argv[1:]

    if not args:
        print("Task Tracker CLI")
        print("Run 'python main.py help' to see available commands")
        return

    command = args[0].lower()
    rest = args[1:]

    if command == "add":
        parse_add_args(rest)

    elif command == "list":
        sort_flag = "--sort-due" in rest
        list_tasks(sort_by_due=sort_flag)

    elif command == "done":
        if not rest:
            print("Error: provide a task ID")
            return
        try:
            task_id = int(rest[0])
        except ValueError:
            print("Error: task ID must be a number")
            return
        mark_complete(task_id)

    elif command == "delete":
        if not rest:
            print("Error: provide a task ID")
            return
        try:
            task_id = int(rest[0])
        except ValueError:
            print("Error: task ID must be a number.")
            return
        delete_task(task_id)

    elif command == "help":
        print_help()

    else:
        print(f"Unknown command: '{command}'")
        print("Run 'python main.py help' to see")


if __name__ == "__main__":
    main()
