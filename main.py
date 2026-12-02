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
import daily_tasks #Used to store data into the DB.
   

def main():
    #Pulls weather data.
    weather_data = grab_data()
    print(weather_data)
    database.table_builder() #Executes the function to create tables for the database. Also builds the database as well if not detected.
    if(weather_data is not None):
        should_refresh = database.weather_refresh(False) #Clears the table, so new data does not over-flow.
        database.weather_insertion(weather_data, should_refresh)#Takes in the JSON data and stores it in the DB, allowing us to only hit the API once per day and not worry about connection loss.
    elif(weather_data is None):
        print("Unable to grab weather data from the OpenMeteo API due to either timeout or IP error.")
    database.philosophy_insertion()#Inserts the initial set of philosphical information into the table.
    #Runs the code for the task modules
    tasks = daily_tasks.task_reader()
    should_refresh = database.tasks_refresh()
    database.tasks_insertion(tasks,should_refresh)

    #builds the application
    service = app.create_app(DB_PATH)
    #Runs the application
    service.run() 

if __name__ == "__main__":
    main()
