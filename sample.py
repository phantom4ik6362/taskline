from datetime import datetime
import os
import cli
from logic import tech_func


 
# Taskline UI samples

# !!! TODO: CREATE LOGIC TO AVOID PROBLEM WITH 99+ days LEFT

def clean_up():
    os.system('cls' if os.name == "nt" else "clear")

class Task:
    def __init__(self, body, deadline=None, priority=None):
        self.body = body
        self.deadline = deadline
        self.priority = priority
        self.status = "todo"
    def complete(self):
        self.status = "done"
    def return_dict(self):
        return {"body": self.body, "deadline": self.deadline, "priority": self.priority, "status": self.status}


task1 = Task("clean", "2026-11-16", 3)
task2 = Task("shower gel", "2026-12-22", 2)
task3 = Task("bugs", "2028-11-12", 3)
task4 = Task("ggggggggggggggggg", "2026-11-23")
task5 = Task("1234512345123412345234")
raw_tasks = [task1, task2, task3, task4, task5]

tasks = tech_func.sort_tasks(raw_tasks)





def request_input():
    print("\n---------------------TASKLINE---------------------\n")
    x = input("Task: ")
    
    clean_up()
    print("---------------------TASKLINE---------------------\n")
    y = input(f"{x} | Deadline [yyyy.mm.dd]: ")
    clean_up()
    print("---------------------TASKLINE---------------------\n")
    z = input(f"{x} | {y} | Priority [1-3]: ")
    clean_up()
    print("\n---------------------TASKLINE---------------------\n")
    print(f"{x} | {y} | {z}")
    print("\n--------------------------------------------------")



request_input() # idea on how input could work