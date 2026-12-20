class Task:
    def __init__(self , title , done = False):
        self.title = title
        self.done = done
    
    def mark_done(self):
        self.done = True
        
    def to_dict(self):
        return {"title" : self.title , "done" : self.done}
    
    def __str__(self):
        status =  "√" if self.done else " "
        return f"[{status}] {self.title}"

class UrgentTask(Task):
    def __init__(self , title , deadline , done = False):
        super().__init__(title,done)
        self.deadline = deadline
        
    def to_dict(self):
        data = super().to_dict()
        data["deadline"] = self.deadline
        return data
    
    def __str__(self):
        base_text = super().__str__()
        return f"{base_text} , {self.deadline} " 