#This file is used to read data from the YAML file and store the correct data in a dict.
import yaml #Used to read the config file for daily tasks.
import datetime #Used to grab today's weekday
from randomizers import (daily_randomization, daily_sample)
from config import TASK_PATH
from database import task_completion_retrieval

def task_reader():
    date = datetime.datetime.today().strftime('%Y-%m-%d')
    #Used to load progress
    progress = dict(task_completion_retrieval())

    current_time = datetime.datetime.now()
    daynumber = current_time.weekday()
    match daynumber:
        case 0:
            weekday = "monday"
        case 1:
            weekday = "tuesday"
        case 2:
            weekday = "wednesday"
        case 3:
            weekday = "thursday"
        case 4:
            weekday = "friday"
        case 5:
            weekday = "saturday"
        case 6:
            weekday = "sunday"
        case _:
            weekday = "none"

    total_tasks = 0 #Determines how many tasks are currently being stored.
    tasks_today = [] #Stores the tasks for today in a list.

    with open(TASK_PATH, 'r') as y:
        tasks = yaml.load(y, Loader=yaml.SafeLoader)

        #Inserts the daily tasks into a list
        daily_length = 1
        daily_task = ""
        if tasks["daily"] is not None: #Prevents None from being added in.
            daily_tasks = tasks["daily"]
        else:
            daily_tasks = [] #init a empty dict instead to prevent nonetype from being added.
        for task_id, task in daily_tasks.items():
            if total_tasks >= 6:
                break
            task['id'] = task_id
            task['creation_date'] = date
            task['progress'] = progress.get(task_id, 0.0)
            tasks_today.append(task)
            total_tasks += 1

        today_length = 1
        today_task = ""
        #Insert the weekday tasks into a list
        if tasks["weekly"][weekday] is not None: #Prevents None from being added in.
            weekday_tasks = tasks["weekly"][weekday]
        else:
            weekday_tasks = [] #init a empty dict instead to prevent nonetype from being added.

        for task_id, task in weekday_tasks.items():
            if total_tasks >= 6:
                break
            task['id'] = task_id
            task['creation_date'] = date
            task['progress'] = progress.get(task_id, 0.0)
            tasks_today.append(task)
            total_tasks += 1
        
        #Insert the random tasks into a list
        random_tasks = tasks["random"] or {}
        leftovers = 6 - total_tasks

        if leftovers > 0 and random_tasks: #Prevents None from being added in.
            keys = list(random_tasks)
            picked = daily_sample("random_tasks", keys, min(leftovers, len(keys)), date)
            for task_id in picked:
                        task = random_tasks[task_id]
                        if total_tasks >= 6:
                            break
                        task['id'] = task_id
                        task['creation_date'] = date
                        task['progress'] = progress.get(task_id, 0.0)
                        tasks_today.append(task)
                        total_tasks += 1
        else:
            print("No tasks were added to the random category.")
    #Returning the lengths, because they are used in flask later for the for-loops
    return tasks_today