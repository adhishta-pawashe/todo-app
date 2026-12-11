FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

tasks = load_tasks()

while True:
    print("\n1. View  2. Add  3. Remove  4. Exit")
    choice = input("Choice: ")

    if choice == "1":
        for i, t in enumerate(tasks, 1):
            print(i, t)
    elif choice == "2":
        tasks.append(input("Task: "))
        save_tasks(tasks)
    elif choice == "3":
        n = int(input("Number: "))
        tasks.pop(n - 1)
        save_tasks(tasks)
    elif choice == "4":
        break