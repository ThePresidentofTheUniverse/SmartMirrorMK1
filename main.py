#***********************************************************************************************************************
# Program..........: SmartMirrorMK1
# Programmers......: Nolan Abbott
# Start Date.......: 11-11-2026
# End Date.........:
# Section..........: 2 at 10am
# GitHub Repo......: https://github.com/ThePresidentofTheUniverse/SmartMirrorMK1
# Description......: This is the SmartMirrorMK1 project, which includes multiple features.
#              
# Features...:
# TODO: CREATE LIST OF FEATURES
#***********************************************************************************************************************
from config import * #Grabs the relative file path for the database
from weather_checker import grab_data #Used to grab weather data
import database #Used to store, retrieve and create tables and database.
import app #Used to run the application
import daily_tasks
import datetime
import weather_recommendations
import alarm_clock



def main():
    #Pulls weather data.
    #weather_data, regionName, city = grab_data()

    #for weather in weather_data:
    #    print(weather)

    #database.table_builder() #Executes the function to create tables for the database. Also builds the database as well if not detected.
    #should_refresh = database.weather_refresh() #Clears the table, so new data does not over-flow.
    #should_refresh = database.weather_insertion(weather_data, should_refresh)#Takes in the JSON data and stores it in the DB, allowing us to only hit the API once per day and not worry about connection loss.

    #database.philosophy_insertion()#Inserts the initial set of philosphical information into the table.
    #Runs the code for the task modules
    #tasks = daily_tasks.task_reader()
    #should_refresh = database.tasks_refresh()
    #database.tasks_insertion(tasks,should_refresh)

    alarm_clock.alarm()

    #builds the application
    #service = app.create_app(DB_PATH)
    #Runs the application
    #service.run()

#ORDER OF DATA TRANSFER TO TASK and SQLite
#1: Tap box/button on html, fire click event (DONE)
#2: JS event handler (function) sends a fetch request with POST to route (DONE)
#3: Route validates the request (DONE)
#4: Route function does a calculation and sends the data to SQLite (thru an update function) (DONE)
#5: Route function collects data from SQLite and sends new data back to JS (DONE)
#6: JS updates the data immediately, showing a proper response


if __name__ == "__main__":
    main()

#NOTICE: I LEFT THE PRINT STATEMENTS IN TO DETERMINE WHERE NONE TYPE IS GETTING RETURNED AT.


#TODO: Lets tackle DAILY TASKS next.
#TODO LATER: Cut down weather section on program and make it show bare minimum (i.e. if chance of rain, show that, other-wise just show temp)
#TODO EVEN LATER: Do something with the region name and city, pass it through to the weather section.
#TODO: It appears that database refresh is still causing errors upon initial bootup for some reason.