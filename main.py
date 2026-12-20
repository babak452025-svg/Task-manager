from storage import load_task
from operations import show_task,add_task,done_task,delete_task,edit_task,add_urgent_task,search_task

def main():
    
    task = load_task()
    while True :
     print("1 = Add , 2 = Done , 3 = Show , 4 = Delete , 5 = Edit , 6 = Add UrgentTask ,7 = search , 8 = Exit ")
     choice = input("which one?")
     if choice == "1":
        add_task(task)
     elif choice == "2":
        done_task(task)        
     elif choice == "3":
        show_task(task)
     elif choice == "4":
        delete_task(task)
     elif choice == "5":
        edit_task(task)
     elif choice == "6":
        add_urgent_task(task)
     elif choice == "7":
        search_task(task)                
     elif choice == "8":
        break  
                
if __name__ == "__main__":
    main()
    