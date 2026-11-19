#This file updates the background color of the program based on the time of day.
import datetime #Used to grab the current time

def time_switch():
    now = datetime.datetime.now() #Grab the current time
    time = now.strftime("%H:%M:%S")

    #Sorts through and finds the correct time.
    if(time > '21:00:00'):
        time_hand="late_evening"
    elif(time > '18:00:00'):
        time_hand="evening"
    elif(time > '15:00:00'):
        time_hand="after_noon"
    elif(time > '12:00:00'):
        time_hand="noon"
    elif(time > '09:00:00'):
        time_hand = "late_morning"
    elif(time > '06:00:00'):
        time_hand = "mid_morning"
    elif(time > '03:00:00'):
        time_hand = "morning_dark"
    else:
        time_hand="mid_night"


    return time_hand