#This file is used to dynamically update the data in the task list
import sys
sys.path.insert(1,'/SmartMirrorMK1') #Allows other modules to be called here
import database #Used to update the database data
import daily_tasks #Used to work with the daily tasks

#Essentially, this just checks to see if the DB should update the tasks to new data
def main():
    should_refresh = database.tasks_refresh()
    if (should_refresh):
        tasks = daily_tasks.task_reader()
        database.tasks_insertion(tasks,should_refresh)


if __name__ == "__main__":
    main()