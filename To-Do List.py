print("Welcome to To-Do List App!")

todo_list = []

def display_menu():
    print(25 * "=")
    print("Menu:")
    print(25 * "-")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")
    print(25*"-")
    print(25 * "=")

    while True:
        choice = input("Choose an option (1-4): ")
        if choice in ['1', '2', '3', '4']:
            return choice
        else:
            print("Invalid choice. Please try again.")

def add_task():
    task = input("Enter the task to add: ")
    todo_list.append(task)
    print(25 * "=")
    print(f'task "{task}" added to the list.')

def view_task():
    if not todo_list:
        print(25 * "-")
        print("No tasks in the list.")
    else:
        print(25 * "-")
        print("Tasks in your To-Do list:")
        for i, task in enumerate(todo_list, start=1):
            print(f"{i}. {task}")
        print(25 * "-")

def remove_task():
    view_task()
    if todo_list:
        try:
            print(25 * "-")
            task_num = int(input("Enter the task number to remove: "))
            if 1 <= task_num <= len(todo_list):
                removed_task = todo_list.pop(task_num - 1)
                print(25 * "-")
                print(f'task "{removed_task}" removed from the list.')
            else:
                print(25 * "-")
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

#Main Loop
while True:
    choice = display_menu()
    if choice == '1':
        add_task()
    elif choice == '2':
        view_task()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        print("Exiting To-Do List App. Goodbye!")
        break