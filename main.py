class Task:
    def __init__(self, name, completed=False):
        self.name = name
        self.completed = completed


class TodoList:

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self, name):
        task = Task(name)
        self.tasks.append(task)
        print("Task added.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for i, task in enumerate(self.tasks, start=1):
            status = "✓" if task.completed else "✗"
            print(f"{i}. {task.name} [{status}]")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            print("Task marked as completed.")

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print("Removed:", removed.name)

    def save_tasks(self):
        file = open("tasks.txt", "w")

        for task in self.tasks:
            line = task.name + "," + str(task.completed) + "\n"
            file.write(line)

        file.close()

    def load_tasks(self):
        try:
            file = open("tasks.txt", "r")

            for line in file:
                name, completed = line.strip().split(",")

                if completed == "True":
                    completed = True
                else:
                    completed = False

                task = Task(name, completed)
                self.tasks.append(task)

            file.close()

        except FileNotFoundError:
            pass


todo = TodoList()

while True:

    print("\n1 Add Task")
    print("2 View Tasks")
    print("3 Complete Task")
    print("4 Remove Task")
    print("5 Exit")

    choice = input("Choose option: ")

    if choice == "1":
        name = input("Enter task: ")
        todo.add_task(name)

    elif choice == "2":
        todo.view_tasks()

    elif choice == "3":
        num = int(input("Enter task number: "))
        todo.complete_task(num - 1)

    elif choice == "4":
        num = int(input("Enter task number: "))
        todo.remove_task(num - 1)

    elif choice == "5":
        todo.save_tasks()
        print("Tasks saved. Exiting program.")
        break