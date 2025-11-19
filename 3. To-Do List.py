# 3. To-Do List App (Text-Based)
# Build a to-do list manager that:
# Allows users to add tasks with priorities (e.g., "Buy milk - high").
# Lets them view the current list, delete tasks by number, and mark tasks as complete.
# Keeps looping until the user types “exit”.
# Shows a summary at the end: number of completed tasks vs pending.
# Skills practiced: lists, string parsing, loops, input, CRUD basics
# Initialize empty to-do list

# -----------------------------
# Simple To-Do List Manager
# -----------------------------

# List to store all tasks
# Each task is a dictionary: {"task": task_description, "completed": True/False}
todo_list = []

# Counter for completed tasks
completed_tasks = 0

print("Welcome to the To-Do List Manager!")

while True:
    # Show the available actions
    print("\nOptions: add, view, delete, complete, exit")
    
    # Ask user what they want to do
    action = input("What would you like to do? ").strip().lower()

    # -----------------------------
    # Add a new task
    # -----------------------------
    if action == "add":
        task = input("Enter the task (e.g., 'Buy milk - high'): ")
        # Add task to the list, mark as not completed
        todo_list.append({"task": task, "completed": False})
        print(f"Added task: {task}")

    # -----------------------------
    # View all tasks
    # -----------------------------
    elif action == "view":
        if len(todo_list) == 0:
            print("Your to-do list is empty.")
        else:
            print("\nTo-Do List:")
            # Loop through tasks and show number, status, and description
            for idx, item in enumerate(todo_list, start=1):
                # ✓ = completed, ✗ = not completed
                if item["completed"]:
                    status = "✓"
                else:
                    status = "✗"
                print(f"{idx}. [{status}] {item['task']}")

    # -----------------------------
    # Delete a task
    # -----------------------------
    elif action == "delete":
        task_num = int(input("Enter the task number to delete: ")) - 1  # subtract 1 because list starts at 0
        if 0 <= task_num < len(todo_list):
            removed_task = todo_list.pop(task_num)
            print(f"Deleted task: {removed_task['task']}")
        else:
            print("Invalid task number.")

    # -----------------------------
    # Mark a task as complete
    # -----------------------------
    elif action == "complete":
        task_num = int(input("Enter the task number to mark as complete: ")) - 1
        if 0 <= task_num < len(todo_list):
            if not todo_list[task_num]["completed"]:
                todo_list[task_num]["completed"] = True
                completed_tasks += 1
                print(f"Marked task as complete: {todo_list[task_num]['task']}")
            else:
                print("Task is already marked as complete.")
        else:
            print("Invalid task number.")

    # -----------------------------
    # Exit the program
    # -----------------------------
    elif action == "exit":
        break

    # -----------------------------
    # Handle invalid input
    # -----------------------------
    else:
        print("Invalid option. Please try again.")

# -----------------------------
# Summary at the end
# -----------------------------
pending_tasks = len(todo_list) - completed_tasks

print("\nTo-Do List Summary:")
print(f"Completed tasks: {completed_tasks}")
print(f"Pending tasks: {pending_tasks}")
print("Goodbye!")



