import json
from models import Task,UrgentTask

def save_task(task_list):
    with open("oop_task.json" , "w") as file:
        data = []
        for t in task_list:
            data.append(t.to_dict())
        json.dump(data , file)
    
def load_task():
 try: 
    with open("oop_task.json" , "r") as file:
        data = json.load(file)
    tasks = []
    for item in data:
        if "deadline" in item:
            tasks.append(UrgentTask(item["title"],item["deadline"],item["done"])) 
        else:   
            tasks.append(Task(item["title"],item["done"]))
    return tasks
 except FileNotFoundError:
    return []