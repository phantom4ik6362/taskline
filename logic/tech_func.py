from datetime import datetime

# Holds sorting algorithm and etc

"""
 P0 overdue
 P1 Priority + deadline, sort by priority
 P2 Deadline, sort by closest
 P3 Priority, sort by priority
 P4 -- random

1. Check does it have a deadline

yes = check is it overdue. If yes - goes to overdue
no = continue

2. check priority

if deadline + priority and not overdue = send to list
if no priority but deadline = send to list
if no deadline but priority = send to list
if nothing = send to a list

then expect futher sorting



 """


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


task1 = Task("must be first, overdue", "2026-11-09", 3)
task2 = Task("second.", "2026-12-25", 3)
task3 = Task("third", "2026-12-25")
task4 = Task("forth", None, 3)
task5 = Task("Last")

tasks = [task1, task2, task3, task4, task5]

today_date = datetime.now().date()
format_str = "%Y-%m-%d"

def get_deadline(task):
    deadline_date = datetime.strptime(task.deadline, format_str).date()
    return deadline_date
def get_priority(task):
    return task.priority    

def sort_tasks(tasks: list) -> list:
    overdue = []
    priority_and_deadline = []
    deadline_no_priority = []
    priority_no_deadline = []
    no_deadline_no_priority = []

    for task in tasks:
        if task.deadline: 
            deadline_date = datetime.strptime(task.deadline, format_str).date()
            remaining_days = deadline_date - today_date
            if remaining_days.days < 0:
                overdue.append(task)
                continue
            else:
                if task.priority:
                    priority_and_deadline.append(task)
                    continue
                else:
                    deadline_no_priority.append(task)
                    continue
        else:
            if task.priority:
                priority_no_deadline.append(task)
                continue
            else:
                no_deadline_no_priority.append(task)
                continue
    result = sorted(overdue, key=get_deadline) + sorted(priority_and_deadline, key=get_deadline) + sorted(deadline_no_priority, key=get_deadline) + sorted(priority_no_deadline, key=get_priority) + no_deadline_no_priority
    return result

