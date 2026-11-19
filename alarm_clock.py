#This file is used to create and work with a basic alarm clock function.
import yaml #Used to read the config file for alarms
import datetime #Used to get the current day of the week
from config import ALARM_PATH
def alarm():
    #Grab the current time
    current_time = datetime.datetime.now()
    #Convert time number days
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

    #Opens the yaml file
    with open(ALARM_PATH, 'r') as y:
        alarms = yaml.load(y, Loader=yaml.SafeLoader) 

        print(alarms['monday'])
        print(alarms['tuesday'])
        print(alarms['wednesday'])
        print(alarms['thursday'])
          