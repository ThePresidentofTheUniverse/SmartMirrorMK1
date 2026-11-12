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

from weather_checker import grab_data #Used to grab weather data
import database #Used to store, retrieve and create tables and database.
import json



def main():
    weather_data, regionName, city = grab_data()

    #THIS SECTION WORKS WITH THE SQLite DATABASE AND TABLES
    database.table_builder() #Executes the function to create tables for the database. Also builds the database as well if not detected.
    database.weather_refresh() #Clears the table, so new data does not over-flow.
    database.weather_insertion(weather_data)#Takes in the JSON data and stores it in the DB, allowing us to only hit the API once per day and not worry about connection loss.

    rows = database.weather_retrieval() #Retreives the weather data

    for row in rows:
        print(row)

    #COMPLETED: GOT SQLite basically working
    #TODO: Get Flask set up so we can see how that looks.

    #print(weather_data, regionName, city)

if __name__ == "__main__":
    main()