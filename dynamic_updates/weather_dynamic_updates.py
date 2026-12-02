#This file is used to allow dynamic updates to occur within the weather table
import sys
sys.path.insert(1, '/SmartMirrorMK1')
import weather_checker
import database #Used to run updates for the data in the tables

def main():
    weather_data = weather_checker.grab_data() #Grabs the weather data
    if(weather_data is not None):
        should_refresh = database.weather_refresh(True) #Runs a forced refresh to clear the table.
        database.weather_insertion(weather_data, should_refresh)


if __name__ == "__main__":
    main()