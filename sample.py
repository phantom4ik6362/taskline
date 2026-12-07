from datetime import datetime
import cli
from logic import tech_func

 
# Taskline UI samples

# !!! TODO: CREATE LOGIC TO AVOID PROBLEM WITH 99+ days LEFT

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


ls2 = f"""
_____________________TASKLINE_____________________

{cli.build_list(tasks)}
__________________________________________________
"""

hs2 = f"""
_____________________COMPLETED_____________________

{cli.build_history(tasks)}
___________________________________________________
"""

print(ls2)
print("\n")
print(hs2)

ls = f""" 
_______TASKLINE_______

(01) clean ----------- | -01d | 08
(02) shower gel ------ | -37d | 07
(03) bugs ------------ | ovrd | 10
(04) 12345123451234512 |      |   
     3451235123 ------ | ---- | --
(05) A --------------- | ---- | --

_______________________
"""

