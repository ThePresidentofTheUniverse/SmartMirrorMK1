#This file is used to create and work with a basic alarm clock function.
import yaml #Used to read the config file for alarms
import datetime #Used to get the current day of the week
from playsound4 import playsound #Used to play the audio
from config import ALARM_PATH, SOUND_PATH
import threading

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

    #Set the timer storage to none
    grab_timer = None
    #Opens the yaml file
    with open(ALARM_PATH, 'r') as y:
        alarms = yaml.load(y, Loader=yaml.SafeLoader) 
        grab_timer = alarms[weekday] #grab data
    #Return the data
    return grab_timer

#This function is used to play the sound of the alarm
#Testing for linux, plays but does not get stopped properly, still does not play audio on linux
alarm_thread = None
alarm_stop = threading.Event()
def alarm_sound(silence_status):
    global alarm_thread
    def play_loop():
        while not alarm_stop.is_set():
            playsound(SOUND_PATH, block=True)
    if alarm_thread is None or not alarm_thread.is_alive():
        alarm_stop.clear()
        alarm_thread = threading.Thread(
            target=play_loop,
            daemon=True
        )
        alarm_thread.start()

def silence_alarm():
    alarm_stop/set()

#def alarm_sound(silence_status):
    #Continuous loop of sound until said otherwise
#    while(silence_status == False):
#        sound = playsound(SOUND_PATH, block=False, volume=100)
#        return silence_status 
