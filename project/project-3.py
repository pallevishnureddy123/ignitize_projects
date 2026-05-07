#LIST MANAGEMENT APP
file_name = "todo_list.json"

def load_tasks():
    try:
        with open (file_name,"r")as file:
            return json.load(file)
    except:
       return{"tasks":[]}

def save_tasks(tasks):
    try:
        with open(file_name, "w")as file:
            return json.load(file)
    except:
        return{"tasks":[]}

def view_task():
    try:
        with open(file_name,"r") as file:

def create_task():
    pass

def mark_take_complete():
    pass

def main():
    tasks = load_tasks()
    
    while True :
        print("\nto-do list manager")
        print("1. view tasks")
        print("2. add task")
        print("3. complete task")
        print("4. exit")
        
        choice = input("enter your choice: ").strip()
        
        if choice == "1":
            view_task()
        elif choice == "2":
            create_task()
        elif choice == "3":
            mark_take_complete()
        elif choice == "4"
            print("goodbye")
            break
        else:
            print("invalid choice. please try again.")
main()
