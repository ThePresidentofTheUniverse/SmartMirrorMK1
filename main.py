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
from config import DB_PATH #Grabs the relative file path for the database
from weather_checker import grab_data #Used to grab weather data
import database #Used to store, retrieve and create tables and database.
import app



def main():
    #Pulls weather data.
    weather_data, regionName, city = grab_data()
    #THIS SECTION WORKS WITH THE SQLite DATABASE AND TABLES

    database.table_builder() #Executes the function to create tables for the database. Also builds the database as well if not detected.
    database.weather_refresh() #Clears the table, so new data does not over-flow.
    database.weather_insertion(weather_data)#Takes in the JSON data and stores it in the DB, allowing us to only hit the API once per day and not worry about connection loss.

    database.philosophy_insertion()#Inserts the initial set of philosphical information into the table.

    #builds the application
    service = app.create_app(DB_PATH)
    #Runs the application
    service.run()

if __name__ == "__main__":
    main()

#TODO: Lets tackle DAILY TASKS next.
#TODO LATER: Cut down weather section on program and make it show bare minimum (i.e. if chance of rain, show that, other-wise just show temp)
#TODO LATER LATER: Fix the weather section to where it shows the two hours of next day (only relevant at night, but still relevant.)
#TODO EVEN LATER: Do something with the region name and city, pass it through to the weather section.