import json
import os

FILE_NAME = "to-do.json"

def input_task():
  if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
      return json.load(file)
  else:
    return []

def save_task(tasks):
  with open(FILE_NAME, "w") as file:
    json.dump(tasks, file)

def show_tasks(tasks):
  if not tasks:
    print("No tasks found.")
    return
  print("Tasks:")
  for index, task in enumerate(tasks, start=1):
    status = "done :)" if task["done"] else "pending :("
    print(f"{index}.{task['task']} [{status}]")
  print()

def add_task(tasks):
  taskname = input("Enter task: ").strip()
  if taskname:
    tasks.append({"task": taskname, "done": False})
    save_tasks(tasks)
  if not taskname:
    print("Task cannot be empty.")
    return
    
def task_done(tasks):
  show_tasks(tasks)
  if not tasks:
    print("No tasks found.")
    return
  try:
    choice = int(input("Enter task number to mark as done: "))
    if 1 <= choice <= len(tasks):
      tasks[choice - 1]["done"] = True
      save_tasks(tasks)
      print("Task marked as done.")
    else:
      print("Invalid task number.")
  except ValueError:
    print("Invalid input. Please enter a valid input!")

def delete_task(tasks):
  show_tasks(tasks)
  if not tasks:
    print("No tasks found.")
    return

  try:
    choice = int(input("Enter task number to delete: "))
    if 1 <= choice <= len(tasks):
      removed = tasks.pop(choice - 1)
      save_task(tasks)
      print(f"Deleted task {removed['task']}\n")
    else:
      print("Invalid task number.")
  except ValueError:
    print("Invalid input. Please enter a valid number!")

def main():
  tasks = input_task()

  while True:
    print("~~~TO DO LIST!~~~\n")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
      show_tasks(tasks)
    elif choice == "2":
      add_task(tasks)
    elif choice == "3":
      task_done(tasks)
    elif choice == "4":
      delete_task(tasks)
    elif choice == "5":
      print("Exiting the program. Thankyou!")
      break
    else:
      print("Invalid choice, please enter a number between 1-5!")

if __name__ == "__main__":
  main()
