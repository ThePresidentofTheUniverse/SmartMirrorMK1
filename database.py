#This python file handles all of the SQL and database stuff for the program
from config import DB_PATH #The path to the database
import sqlite3 #This allows me to not have to use a full-fledge database system (e.g. Postgres, MariaDB), acting as a database for just this program.
from contextlib import closing 
from datetime import datetime #Allows me to query based off of the current hour.
from daily_philosophy import grab_philosophy_data #Used to grab philosophy data

# This function is used to build the inital tables used for the program.
def table_builder():
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    #Builds the weather table.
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

    #Builds the philosophy table (Since the API is smaller, I want to store the 15 records in-case it goes down) The idea_id is stored so when a new random philosophy is grabbed, it can verify that the id is different.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS stored_philosophy_data (
    id INTEGER PRIMARY KEY,
    idea_id INTEGER,
    quote TEXT,
    author VARCHAR(100)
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

#Inserts initial data from daily_philosophy
def philosophy_insertion():
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    #Checks total rows inserted
    cursor.execute("SELECT COUNT(*) FROM stored_philosophy_data")
    for row in cursor.fetchall():
        post_id = row[0]    

    #Inserts up to 15 random philosophy quotes into the table if there is not 15 of them.
    if(post_id != 15):
 
        #Keeps adding rows until 15 are stored.
        id_list = [] #Initialize null list
        rows = [] #Initialize null list
        while post_id < 15:
            philosophy_data = grab_philosophy_data() #This forces the number to reroll each time.

            if philosophy_data["id"] in id_list:
                print("Duplicate id grabbed; skipping over it.") #Preventing duplicate entries
            else:
                id_list.append(philosophy_data["id"]) #Adds id to list
                rows.append(philosophy_data) #Adds philosophy data to list
                post_id += 1

        #Updates the key in each row in the dictionary
        for row in rows:
            row["idea_id"] = row("id") #Changes the id key to idea_id instead to prevent weird data insertion issue.

        #NOTE: data seems to be getting stored, but not in the format it is needed to be stored in.
        with closing(sqlite3.connect(DB_PATH)) as conn:
            with conn: #Commits on success, rolls back on error
                cursor.executemany(#This allows me to execute a large sum a values once, using the question marks as place-holders
                    "INSERT INTO stored_philosophy_data (idea_id, quote, author) VALUES (:idea_id, :quote, :author)", rows)

    else: #Used to update a single row of new data randomly
         update_statement = ""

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

    #used to prevent crash if table is empty.
    cursor.execute("SELECT COUNT(*) FROM weather_data")
    for row in cursor.fetchall():
        post_id = row[0]   
    if (post_id > 0): #This is used to prevent the table from deleting nothing, which prevents crashing.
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