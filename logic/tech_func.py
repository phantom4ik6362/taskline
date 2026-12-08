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

then each category gets sorted by either priority or deadline,
using default sort function, and custom get_deadline and get_priority functions
 """

today_date = datetime.now().date()
format_str = "%Y-%m-%d"

def get_deadline(task: object) -> object:
    deadline_date = datetime.strptime(task.deadline, format_str).date()
    return deadline_date 

def get_priority(task: object) -> int:
    return task.priority    

def sort_tasks(tasks: list) -> list:
    overdue = [] # stores
    priority_and_deadline = [] # task
    deadline_no_priority = [] # categories
    priority_no_deadline = [] # by
    no_deadline_no_priority = [] # list

    for task in tasks:
        if task.deadline: 
            deadline_date = get_deadline(task) # reuses function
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
            
    result = (sorted(overdue, key=get_deadline)
     + sorted(priority_and_deadline, key=get_deadline)
      + sorted(deadline_no_priority, key=get_deadline)
       + sorted(priority_no_deadline, key=get_priority)
        + no_deadline_no_priority) # builds final list

    return result

def sort_history(tasks: list) -> list:
    return tasks.reverse() # lol, quite simple. But we must be sure that they are added and read from DB in same order
