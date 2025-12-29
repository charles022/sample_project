import sys
from core.manager import TaskManager

def print_menu():
    print("\n--- Todo List Manager ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

def main():
    manager = TaskManager()
    
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == '1':
            desc = input("Enter task description: ")
            manager.add_task(desc)
        elif choice == '2':
            manager.list_tasks()
        elif choice == '3':
            try:
                idx = int(input("Enter task number to complete: "))
                manager.complete_task(idx)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '4':
            try:
                idx = int(input("Enter task number to delete: "))
                manager.delete_task(idx)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()

