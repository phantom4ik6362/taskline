import datetime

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


task1 = Task("clean", "2026-11-16", 3)
task2 = Task("shower gel", "2026-12-22", 2)
task3 = Task("bugs", "2028-11-12", 3)
task4 = Task("ggggggggggggggggg", "2026-11-23")
task5 = Task("1234512345123412345234")
tasks = [task1, task2, task3, task4, task5]

today_date = datetime.now().date()
format_str = "%Y-%m-%d"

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
                deadline_status = "ovrd"

