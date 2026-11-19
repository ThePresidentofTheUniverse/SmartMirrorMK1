#This file is used to read data from the YAML file and store the correct data in a dict.
import yaml #Used to read the config file for daily tasks.
import datetime #Used to grab today's weekday
from randomizers import daily_randomization
from config import TASK_PATH
from database import task_completion_retrieval

def task_reader():
    date = datetime.datetime.today().strftime('%Y-%m-%d')
    progress_adder = 0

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

    number_list = []
    #Produces a random set of numbers and stores them. prevents duplicate entries from occuring.
    while len(number_list) < 6:
        rand = daily_randomization("tasks")
        if rand in number_list:
            print("Duplicate entry stopped, continuing.")
        else:
            number_list.append(rand)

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
        while (daily_length - 1) < 3 and total_tasks < 6: #Prevents more than six being stored.

            #Allows me to easily add in the daily tasks through a match-case.
            match (daily_length):
                case 1:
                    daily_task = "daily_one"
                case 2:
                    daily_task = "daily_two"
                case 3:
                    daily_task = "daily_three"
                case 4:
                    daily_task = "daily_four"
                case 5:
                    daily_task = "daily_five"
                case 6:
                    daily_task = "daily_six"
                case _:
                    daily_task = "daily_one"

            daily_tasks[daily_task]['id'] = daily_task
            daily_tasks[daily_task]['creation_date'] = date
            #Used to load progress
            progress = task_completion_retrieval()
            if(progress[progress_adder][1] != 0):
                    daily_tasks[daily_task]['progress'] = progress[progress_adder][1]
                    progress_adder = progress_adder + 1
            
            tasks_today.append(daily_tasks[daily_task])

            daily_length += 1
            total_tasks += 1

        today_length = 1
        today_task = ""
        #Insert the weekday tasks into a list
        if tasks["weekly"][weekday] is not None: #Prevents None from being added in.
            weekday_tasks = tasks["weekly"][weekday]
        else:
            weekday_tasks = [] #init a empty dict instead to prevent nonetype from being added.
        while (today_length - 1) < len(weekday_tasks) and total_tasks < 6: #Prevents more than six being stored.

            #Allows me to add in the weekday tasks easily through a match-case.
            match(today_length):
                case 1:
                    today_task = f"{weekday}_one"
                case 2:
                    today_task = f"{weekday}_two"
                case 3:
                    today_task = f"{weekday}_three"
                case 4:
                    today_task = f"{weekday}_four"
                case 5:
                    today_task = f"{weekday}_five"
                case 6:
                    today_task = f"{weekday}_six"
                case _:
                    today_task = f"{weekday}_one"
            
            weekday_tasks[today_task]['id'] = today_task
            weekday_tasks[today_task]['creation_date'] = date
            #Used to load progress
            progress = task_completion_retrieval()
            if(progress[progress_adder][1] != 0):
                    progress_adder = progress_adder + 1
                    weekday_tasks[today_task]['progress'] = progress[progress_adder][1]
            tasks_today.append(weekday_tasks[today_task])
            today_length += 1
            total_tasks += 1

        #Insert the random tasks into a list
    
        if tasks["random"] is not None: #Prevents None from being added in.
            random_tasks = []

            rand_id_track = []
            while total_tasks != 6:
                random_selection = daily_randomization("true_random_task")
                chosen_number = number_list[random_selection]
                if chosen_number in rand_id_track:
                    print("preventing duplicate entry")
                else:
                    rand_id_track.append(chosen_number)
                  #Adds in the random tasks through assigning their correct name.
                    match (chosen_number):
                        case 1:
                            chosen_number = "random_one"
                        case 2:
                            chosen_number = "random_two"
                        case 3:
                            chosen_number = "random_three"
                        case 4:
                            chosen_number = "random_four"
                        case 5:
                            chosen_number = "random_five"
                        case 6:
                            chosen_number = "random_six"
                        case 7:
                            chosen_number = "random_seven"
                        case 8:
                            chosen_number = "random_eight"
                        case 9:
                            chosen_number = "random_nine"
                        case 10:
                            chosen_number = "random_ten"
                        case 11:
                            chosen_number = "random_eleven"
                        case 12:
                            chosen_number = "random_twelve"
                        case 13:
                            chosen_number = "random_thirteen"
                        case 14:
                            chosen_number = "random_fourteen"
                        case 15:
                            chosen_number = "random_fifteen"
                        case _:
                            chosen_number = "random_one"
                    tasks["random"][chosen_number]["id"] = chosen_number
                    tasks["random"][chosen_number]["creation_date"] = date
                    if(progress[progress_adder][1] != 0):
                            progress_adder = progress_adder + 1
                            tasks["random"][chosen_number]['progress'] = progress[progress_adder][1]
                    random_tasks.append(tasks["random"][chosen_number])
                    print(rand_id_track)
                    total_tasks+= 1

            for task in random_tasks: #Fills the rest of of the task list with the random tasks.

                tasks_today.append(task)
            
        else:
            print("No tasks were added to the random category.")
    #Returning the lengths, because they are used in flask later for the for-loops
    return tasks_today