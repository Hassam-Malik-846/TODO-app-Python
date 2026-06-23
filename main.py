tasks = []
import json

def addtasks():
    task = input("Enter Your Task: ")
    tasks.append({"name":task, "done" : False})
    print("Added: ", task)
    savetask()

def showtask():
    for i, task in enumerate(tasks, start=1):
        status = "OK" if task["done"] else "NO"
        print(i, status, "- ", task["name"])

def removetask():
    if not tasks:
        print("NO tasks yet....")
        return
    showtask() #nicer UI
    removing = input("Enter the task number: ")
    index = int(removing) - 1
    if 0 <=index < len(tasks):
        tasks.pop(index)
        print("Task Removed")
        savetask()
    else:
        print("Invalid Number")
    
def marktask():
    if not tasks:
        print("NO tasks yet....")
        return
    while True:
        try:    
            marked = int(input("Enter Completed Task (Press 0 to go back): "))
        except ValueError:
            print("Please enter a number")
            continue
        if 0 < marked <= len(tasks):
            tasks[marked - 1]["done"] = True
            savetask()
        elif marked == 0:
            break
        else:
            print("Invalid Input")

def savetask():
    with open("Tasks.json", "w") as f:
        json.dump(tasks, f, indent= 4 )

def loadtask():
    global tasks
    try:
        with open("Tasks.json", "r") as f:
            tasks = json.load(f)
            print("Tasks loaded succesfully")
    except FileNotFoundError:
        print("Please save the file first.")
        tasks = []

loadtask()
print("----------Todo App----------")
print("Choose an option: ")
print("1 = Add Task")
print("2 = Remove Task")
print("3 = Show Tasks")
print("4 = Mark Tasks")
print("5 = Load Tasks")
while True:
    try:  
        option = int(input("Your Choice (Press 0 to exit): "))
    except ValueError:
        print("Please Enter a number: ")  
        continue
    if option == 1:
        addtasks()
    elif option == 2:
        removetask()
    elif option == 3:
        showtask()
    elif option == 4:
        marktask()
    elif option == 0:
        savetask()
        break
    else:
        print("Invalid Choice")