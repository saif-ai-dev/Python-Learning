tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nYour task list is empty.")
    else:
        print("\n===== YOUR TASK LIST =====")
        for i, task in enumerate(tasks, start = 1):
            print(f"{i}. {task}")

while True:
    print("\n===== TO-DO LIST APP =====")
    print("1. Add  Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == '1':
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == '2':
        show_tasks()

    elif choice == '3':
        show_tasks()

        if len(tasks) > 0:
            try:
                number = int(input("Enter task number to complete: "))

                if 1 <= number <= len(tasks):
                    tasks[number -1] = "✅" + tasks[number - 1]
                    print("Task completed successfully!")
                else:
                    print("Invalid task number!")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == '4':
        show_tasks()

        if len(tasks) > 0:
            try:
                number = int(input("Enter task number to delete: "))

                if 1 <= number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    print("Deleted:", removed)
                else:
                    print("Invalid task number!")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == '5':
            print("Thank you for using To-Do List App!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")
