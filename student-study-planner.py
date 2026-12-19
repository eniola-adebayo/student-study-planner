
from datetime import datetime

FILE_NAME = "study_tasks.txt"


# GET NON-EMPTY TEXT
def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


# GET VALID DEADLINE
def get_deadline():
    while True:
        deadline = input("Enter deadline (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(deadline, "%d-%m-%Y")
            return deadline

        except ValueError:
            print("Invalid date. Use DD-MM-YYYY.")


# LOAD SAVED TASKS
def load_tasks():
    tasks = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 5:
                    task = {
                        "subject": parts[0],
                        "title": parts[1],
                        "deadline": parts[2],
                        "priority": parts[3],
                        "completed": parts[4] == "True"
                    }

                    tasks.append(task)

    except FileNotFoundError:
        pass

    return tasks


# SAVE TASKS
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            line = (
                task["subject"] + "|" +
                task["title"] + "|" +
                task["deadline"] + "|" +
                task["priority"] + "|" +
                str(task["completed"]) + "\n"
            )

            file.write(line)


# DISPLAY TASKS
def display_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"

        print("\nTask", number)
        print("Subject:", task["subject"])
        print("Description:", task["title"])
        print("Deadline:", task["deadline"])
        print("Priority:", task["priority"])
        print("Status:", status)


# ADD A NEW TASK
def add_task(tasks):
    print("\n===== ADD NEW STUDY TASK =====")

    subject = get_text("Enter subject: ")
    title = get_text("Enter task description: ")
    deadline = get_deadline()

    while True:
        priority = input(
            "Priority (High / Medium / Low): "
        ).strip().title()

        if priority in ["High", "Medium", "Low"]:
            break

        print("Choose High, Medium, or Low.")

    task = {
        "subject": subject,
        "title": title,
        "deadline": deadline,
        "priority": priority,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("\nTask added successfully!")


# VIEW ALL TASKS
def view_tasks(tasks):
    print("\n===== ALL STUDY TASKS =====")
    display_tasks(tasks)


# MARK TASK AS COMPLETED
def complete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks(tasks)

            print("Task marked as completed!")

        else:
            print("Task number does not exist.")

    except ValueError:
        print("Enter a valid whole number.")


# EDIT AN EXISTING TASK
def edit_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to edit: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

    except ValueError:
        print("Enter a valid whole number.")
        return

    task = tasks[number - 1]

    print("\nPress Enter to keep the current value.")

    subject = input(
        "New subject (" + task["subject"] + "): "
    ).strip()

    title = input(
        "New description (" + task["title"] + "): "
    ).strip()

    if subject:
        task["subject"] = subject

    if title:
        task["title"] = title

    change_deadline = input(
        "Change deadline? (yes/no): "
    ).strip().lower()

    if change_deadline == "yes":
        task["deadline"] = get_deadline()

    change_priority = input(
        "Change priority? (yes/no): "
    ).strip().lower()

    if change_priority == "yes":
        while True:
            priority = input(
                "New priority (High / Medium / Low): "
            ).strip().title()

            if priority in ["High", "Medium", "Low"]:
                task["priority"] = priority
                break

            print("Choose High, Medium, or Low.")

    save_tasks(tasks)

    print("\nTask updated successfully!")


# DELETE A STUDY TASK
def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to delete: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

    except ValueError:
        print("Enter a valid whole number.")
        return

    confirmation = input(
        "Are you sure you want to delete this task? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        removed_task = tasks.pop(number - 1)
        save_tasks(tasks)

        print("\nTask deleted successfully!")
        print("Deleted task:", removed_task["title"])

    else:
        print("Deletion cancelled.")


# VIEW PENDING TASKS
def view_pending(tasks):
    print("\n===== PENDING TASKS =====")

    pending = [
        task for task in tasks
        if not task["completed"]
    ]

    display_tasks(pending)


# VIEW STUDY PROGRESS
def view_progress(tasks):
    total = len(tasks)

    completed = sum(
        1 for task in tasks if task["completed"]
    )

    pending = total - completed

    print("\n===== STUDY PROGRESS =====")
    print("Total tasks:", total)
    print("Completed tasks:", completed)
    print("Pending tasks:", pending)

    if total > 0:
        percentage = (completed / total) * 100
        print("Completion rate:", round(percentage, 2), "%")
    else:
        print("Completion rate: 0%")


# DETECT OVERDUE TASKS
def view_overdue(tasks):
    print("\n===== OVERDUE TASKS =====")

    today = datetime.now().date()

    overdue = []

    for task in tasks:
        deadline = datetime.strptime(
            task["deadline"], "%d-%m-%Y"
        ).date()

        if not task["completed"] and deadline < today:
            overdue.append(task)

    if not overdue:
        print("You have no overdue tasks!")
        return

    display_tasks(overdue)


# SORT TASKS BY PRIORITY
def sort_by_priority(tasks):
    print("\n===== TASKS SORTED BY PRIORITY =====")

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda task: priority_order.get(
            task["priority"], 4
        )
    )

    display_tasks(sorted_tasks)


# SORT TASKS BY DEADLINE
def sort_by_deadline(tasks):
    print("\n===== TASKS SORTED BY DEADLINE =====")

    sorted_tasks = sorted(
        tasks,
        key=lambda task: datetime.strptime(
            task["deadline"], "%d-%m-%Y"
        )
    )

    display_tasks(sorted_tasks)


# MAIN PROGRAM
def main():
    tasks = load_tasks()

    while True:
        print("\n================================")
        print("       STUDENT STUDY PLANNER")
        print("================================")
        print("1. Add a new study task")
        print("2. View all tasks")
        print("3. Mark task as completed")
        print("4. View pending tasks")
        print("5. View study progress")
        print("6. Edit a study task")
        print("7. Delete a study task")
        print("8. View overdue tasks")
        print("9. Sort tasks by priority")
        print("10. Sort tasks by deadline")
        print("11. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            view_pending(tasks)

        elif choice == "5":
            view_progress(tasks)

        elif choice == "6":
            edit_task(tasks)

        elif choice == "7":
            delete_task(tasks)

        elif choice == "8":
            view_overdue(tasks)

        elif choice == "9":
            sort_by_priority(tasks)

        elif choice == "10":
            sort_by_deadline(tasks)

        elif choice == "11":
            print("\nYour study tasks have been saved.")
            print("Thank you for using Student Study Planner!")
            break

        else:
            print("Invalid choice. Select 1 to 11.")


main()
