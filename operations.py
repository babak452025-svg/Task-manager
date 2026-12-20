from models import Task,UrgentTask
from storage import save_task


def show_task(task_list):
    for index, item in enumerate(task_list, start=1):
        print(f"{index}. {item}")
                
def add_task(task_list):
    new_task = input("Enter task: ")
    task_list.append(Task(new_task))
    save_task(task_list)
        
        
def done_task(task_list):
    try:  
        num = int(input("Enter task number to mark as done: "))
        if num <= 0 :
             raise IndexError
        task_list[num-1].mark_done()
        save_task(task_list)
        print("Task marked as Done")
    except ValueError:
        print("please type integer")
    except IndexError:
        print("please type correct integer") 
        
def delete_task(task_list):
    try:
        num = int(input("Enter task number to delete: "))
        if num <= 0 :
            raise IndexError
        task_list.pop(num-1)
        save_task(task_list)
        print("Task deleted")
    except ValueError :
        print("please type integer")    
    except IndexError:
        print("please type correct integer")    
        
def edit_task(task_list):
    try:
        num = int(input("Enter task number to Edit: "))
        if num <= 0 :
            raise IndexError
        selected_task = task_list[num - 1]
        new_title = input("Enter new title : ")
        selected_task.title = new_title
        save_task(task_list)
        print("task edited")
    except ValueError :
        print("please type integer")    
    except IndexError:
        print("please type correct integer")     

def add_urgent_task(task_list):
    new_task = input("Enter task: ")
    deadline = input("Enter deadline: ")
    task_list.append(UrgentTask(new_task , deadline))
    save_task(task_list)    
    
def search_task(task_list):
 num = input("Enter task number to search : ").lower()
 found = False
 for index , item in enumerate(task_list, start=1):
    if num in item.title.lower():
        found = True
        print(f"{index}.{item}")
        
 if not found:
    print("not found")