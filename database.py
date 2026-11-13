#This python file handles all of the SQL and database stuff for the program
from config import DB_PATH #The path to the database
import sqlite3 #This allows me to not have to use a full-fledge database system (e.g. Postgres, MariaDB), acting as a database for just this program.
from datetime import datetime #Allows me to query based off of the current hour.

# This function is used to build the inital tables used for the program.
def table_builder():
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    #Builds the weather table.
    #NOTE TO SELF: hour should be subtracted by one to account for auto-incrementing.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
        hour INTEGER PRIMARY KEY,
        temperature DOUBLE,
        cloud_cover INTEGER,
        wind_speed DOUBLE,
        rain FLOAT,
        showers FLOAT,
        snowfall FLOAT,
        wind_direction VARCHAR(5),
        uv_index FLOAT
        )
    """)

    conn.commit() #Applies the changes

    conn.close() #Closes the connection to the database.

#----------------------------------
#INSERTION STATEMENTS FOR TABLES
#----------------------------------

#Inserts the data from weather_checker into the table
def weather_insertion(weather_data):
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    #Build the initial insert statement.
    insert_statement = "INSERT INTO weather_data (hour, temperature, cloud_cover, wind_speed, rain, showers, snowfall, wind_direction, uv_index) VALUES "

    #Iterates through each item and stores it in weather table

    for number in range(1,24):

        #Pull cardinal direction
        cardinal = wind_direction(weather_data["hourly"]["wind_direction_10m"][number])



        value_start = "(" #Start of the value
        #Create an organized data for insert statement.
        value_data = str(number) + ", " + str(weather_data["hourly"]["temperature_2m"][number]) + ", " + str(weather_data["hourly"]["cloud_cover"][number]) + ", "+ str(weather_data["hourly"]["wind_speed_10m"][number]) + ", "+ str(weather_data["hourly"]["rain"][number]) + ", "+ str(weather_data["hourly"]["showers"][number]) + ", "+ str(weather_data["hourly"]["snowfall"][number]) + ", "+ "\'"+cardinal+"\'" + ", " + str(weather_data["hourly"]["uv_index"][number])

        #creates insert statement correctly.
        if number >= 23:
            completed_value = value_start + value_data + ")"
        else:
            completed_value = value_start + value_data + "), "
        #Add data to insert statement
        insert_statement = insert_statement + completed_value

    #Executes the insert statement
    cursor.execute(
        insert_statement
    )

    conn.commit() #Applies the changes

    conn.close() #Closes the connection to the database.

#----------------------------------
#RETREIVE STATEMENTS FOR TABLES
#----------------------------------

#Retrieves the data from the weather table.
def weather_retrieval():
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    #conn.row_factory = sqlite3.Row #rows now know their name
    cursor = conn.cursor() #Allows queries to be executed

    #This grabs data for now and the next two hours.
    hour = datetime.now()
    cursor.execute(f"SELECT * FROM weather_data WHERE hour >= {hour.hour} AND hour <= {hour.hour + 2} ") #Calls the data
    rows = cursor.fetchall() #stores the selected data
    
    conn.close() #Closes the connection to the database.

    return rows #Returns the data.


#----------------------------------
#DELETE STATEMENTS FOR TABLES
#----------------------------------

# Used to clear the data in table for new data to be inserted.
def weather_refresh():
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    for number in range(1,24):
        cursor.execute(f"DELETE FROM weather_data WHERE hour = {number}") #Clears the rows

    conn.commit() #Applies the changes
    conn.close() #Closes the connection to the database.


#-------------------
#HELPER FUNCTIONS
#-------------------

#This function is used to convert the numbers to directions for wind direction data
def wind_direction(direction):

    #Initiate a default direction
    cardinal = "Unknown"

    #Determines the correct word for the direction.
    if(direction >= 350 or direction <= 10):
        cardinal = "North"
    elif(direction > 10 and direction < 80):
        cardinal = "North-East"
    elif(direction >= 80 and direction <= 100):
        cardinal = "East"
    elif(direction > 100 and direction < 170):
        cardinal = "South-East"
    elif(direction >= 170 and direction <= 190):
        cardinal = "South"
    elif(direction > 190 and direction < 260):
        cardinal = "South-West"
    elif(direction >= 250 and direction <= 280):
        cardinal = "West"
    elif(direction > 280 and direction < 350):
        cardinal = "North-West"

    return cardinal