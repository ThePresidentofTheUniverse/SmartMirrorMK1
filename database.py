#This python file handles all of the SQL and database stuff for the program
from config import DB_PATH #The path to the database
import sqlite3 #This allows me to not have to use a full-fledge database system (e.g. Postgres, MariaDB), acting as a database for just this program.
from datetime import datetime #Allows me to query based off of the current hour.
from daily_philosophy import grab_philosophy_data #Used to grab philosophy data
from randomizers import daily_randomization #Used to handle randomizations easier.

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
        uv_index FLOAT,
        creation_date DATETIME
        )
    """)

    #Builds the philosophy table (Since the API is smaller, I want to store the 15 records in-case it goes down) The idea_id is stored so when a new random philosophy is grabbed, it can verify that the id is different.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS stored_philosophy_data (
    id INTEGER PRIMARY KEY,
    idea_id INTEGER,
    quote TEXT,
    author VARCHAR(100),
    creation_date DATETIME
    )
    """)

    #Builds the task table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS daily_tasks_data (
    id VARCHAR(100) PRIMARY KEY,
    completion_progress FLOAT,
    type VARCHAR(10),
    creation_date DATETIME
    )
    """)

    conn.commit() #Applies the changes

    conn.close() #Closes the connection to the database.

#----------------------------------
#INSERTION STATEMENTS FOR TABLES
#----------------------------------

#Inserts the data from weather_checker into the table
def weather_insertion(weather_data, refresh):

    if(refresh):
        conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
        cursor = conn.cursor() #Allows queries to be executed
        date = datetime.today().strftime('%Y-%m-%d')

        #Build the initial insert statement.
        insert_statement = "INSERT INTO weather_data (hour, temperature, cloud_cover, wind_speed, rain, showers, snowfall, wind_direction, uv_index, creation_date) VALUES "

        #Iterates through each item and stores it in weather table

        for number in range(1,26):

            #Pull cardinal direction
            cardinal = wind_direction(weather_data["hourly"]["wind_direction_10m"][number])

            value_start = "(" #Start of the value
            #Create an organized data for insert statement.
            value_data = str(number) + ", " + str(weather_data["hourly"]["temperature_2m"][number]) + ", " + str(weather_data["hourly"]["cloud_cover"][number]) + ", "+ str(weather_data["hourly"]["wind_speed_10m"][number]) + ", "+ str(weather_data["hourly"]["rain"][number]) + ", "+ str(weather_data["hourly"]["showers"][number]) + ", "+ str(weather_data["hourly"]["snowfall"][number]) + ", "+ "\'"+cardinal+"\'" + ", " + str(weather_data["hourly"]["uv_index"][number]) + ", " + f"\'{date}\'"

            #creates insert statement correctly.
            if number >= 25:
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
    connectionError = False #Used to determine if there was a connection error.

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
            if(philosophy_data is not None): #Prevents null data from crashing the program
                if philosophy_data["id"] in id_list:
                    print("Duplicate id grabbed; skipping over it.") #Preventing duplicate entries
                else:
                    id_list.append(philosophy_data["id"]) #Adds id to list
                    rows.append(philosophy_data) #Adds philosophy data to list
                    post_id += 1
            else: #Stops while loop
                post_id += 1
                connectionError = True
                print("Unable to connect to Philosophy API. No data was grabbed.")
        if(not connectionError):
            #Updates the key in each row in the dictionary
            for row in rows:
                date = datetime.today().strftime('%Y-%m-%d')
                row["idea_id"] = row.pop("id") #Changes the id key to idea_id instead to prevent weird data insertion issue.
                row["quote"] = row.pop("quote")
                row["author"] = row.pop("author")
                row["creation_date"] = date
            insert_statement = "INSERT INTO stored_philosophy_data (idea_id, quote, author, creation_date) VALUES (:idea_id, :quote, :author, :creation_date)"
            cursor.executemany(insert_statement, rows)

        conn.commit()
        conn.close()

    else: #Used to update a single row of new data at random, inserting new data, at random.
        cursor.execute("SELECT idea_id FROM stored_philosophy_data") #Call idea_id from data
        current_idea_id = cursor.fetchall()
        date = datetime.today().strftime('%Y-%m-%d')

        philosophy_data = "" #Store data externally.
        #Loops if the same data is grabbed, only inserting it once it is confirmed to be unique.
        loop = True
        while loop:
            philosophy_data = grab_philosophy_data() #This grabs the data at random once.
            if(philosophy_data is not None):
                if philosophy_data["id"] not in current_idea_id:

                    #Updates the key in the data it grabbed
                    philosophy_data["idea_id"] = philosophy_data.pop("id") #Changes the id key to idea_id instead to prevent weird data insertion issue.
                    philosophy_data["quote"] = philosophy_data.pop("quote")
                    philosophy_data["author"] = philosophy_data.pop("author")
                    philosophy_data["creation_date"] = date
                    
                    #Used to randomly insert data based on the date.
                    number = daily_randomization("philosophy_replace")
                    #Write update statement for SQLite.
                    update_statement = f"UPDATE stored_philosophy_data SET idea_id = (:idea_id), quote = (:quote), author = (:author), creation_date = (:creation_date) WHERE id = {number}"

                    #Execute and save update
                    cursor.execute(update_statement, philosophy_data)
                    conn.commit()
            conn.close()
            loop = False #Kill loop

#Inserts daily task data into the table. This is used to track the progress of the data
def tasks_insertion(task_data, refresh):

    if(refresh):
        conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
        cursor = conn.cursor() #Allows queries to be executed

        insert_statement = "INSERT INTO daily_tasks_data (id, completion_progress, type, creation_date) VALUES (:id, 0.00, :type, :creation_date)"
        cursor.executemany(insert_statement, task_data)

        conn.commit() #Applies the changes
        conn.close() #Closes the connection to the DB

#A special update statement made for the tasks data table
def tasks_update(task_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    #Updates the table with new user input data
    update_statement = f"UPDATE daily_tasks_data SET completion_progress = {task_data["completion_progress"]} WHERE id = \'{str(task_data["id"])}\';"
    cursor.execute(update_statement)
    #Selects the data from the table to return it.
    select_statement = f"SELECT completion_progress FROM daily_tasks_data WHERE id = \'{str(task_data["id"])}\';"
    cursor.execute(select_statement)
    rows = cursor.fetchall()
    conn.commit()
    conn.close()

    return rows

#This is specifically used for the buttons
def task_add_one(task_id, target):
    today = datetime.today().strftime('%Y-%m-%d')
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE daily_tasks_data "
            "SET completion_progress = MIN(completion_progress + 1, ?) "
            "WHERE id = ? AND creation_date = ?",
            (target, task_id, today),
        )
        if cursor.rowcount == 0:      # no row for this task today
            return None
        cursor.execute(
            "SELECT completion_progress FROM daily_tasks_data WHERE id = ? AND creation_date = ?",
            (task_id, today),
        )
        progress = cursor.fetchone()[0]
        conn.commit()
        return {"id": task_id, "progress": progress}
    finally:
        conn.close()

#----------------------------------
#RETREIVE STATEMENTS FOR TABLES
#----------------------------------

#Retrieves the data from the weather table.
def weather_retrieval(now=None):
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed

    #This grabs data for now and the next two hours.
    hour = now or datetime.now()
    cursor.execute(f"SELECT * FROM weather_data WHERE hour >= {hour.hour} AND hour <= {hour.hour + 2} ") #Calls the data
    rows = cursor.fetchall() #stores the selected data
    
    conn.close() #Closes the connection to the database.

    return rows #Returns the data.

#Retrieves data from one of the rows from the philosophy table
#Grab a random id and pull it from the table
def philosophy_retrieval():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = lambda cursor, row: row[0]
    c = conn.cursor()

    #Grabs data randomly based on the date.
    number = daily_randomization("philosophy")
    #Found an effective way to pull the data and then return it.
    quote_list = c.execute(f"SELECT quote FROM stored_philosophy_data WHERE id = {number}").fetchall()
    quote = quote_list[0]
    author_list = c.execute(f"SELECT author FROM stored_philosophy_data WHERE id = {number}").fetchall()
    author = author_list[0]
    
    conn.close()
    return quote, author #Returns the data.

#Retrieves the current progress of all of the tasks
def task_completion_retrieval():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, completion_progress FROM daily_tasks_data;")
    rows = cursor.fetchall()
    conn.close()
    return rows

#----------------------------------
#DELETE STATEMENTS FOR TABLES
#----------------------------------

# Used to clear the data in table for new data to be inserted.
def weather_refresh(override):
    conn = sqlite3.connect(DB_PATH) #Connects to the database. Automatically creates the DB if it does not exist
    cursor = conn.cursor() #Allows queries to be executed
    date = datetime.today().strftime('%Y-%m-%d')
    should_refresh = False

    #used to prevent crash if table is empty.
    cursor.execute("SELECT COUNT(*) FROM weather_data")
    for row in cursor.fetchall():
        post_id = row[0]
    if (post_id > 0): #This is used to prevent the table from deleting nothing, which prevents crashing.
        cursor.execute("SELECT creation_date FROM weather_data")
        for row in cursor.fetchall():
            creation_date = row[0]
        if (creation_date != date):
            should_refresh = True
            for number in range(1,26):
                cursor.execute(f"DELETE FROM weather_data WHERE hour = {number}") #Clears the rows
    #This is used for if the table has no data at all
    if(post_id == 0):
        should_refresh = True

    #This here is used to override the above and refresh the data anyways if needed
    if(override == True):
        should_refresh = True
        for number in range(1,26):
            cursor.execute(f"DELETE FROM weather_data WHERE hour = {number}") #Clears the rows
            
    conn.commit() #Applies the changes
    conn.close() #Closes the connection to the database.

    return should_refresh

    

def tasks_refresh():
    conn = sqlite3.connect(DB_PATH) #Connects to the DB
    cursor = conn.cursor() #Allowsd queries to be executed
    date = datetime.today().strftime('%Y-%m-%d')
    should_refresh = False

    #used to prevent crash if table is empty.
    cursor.execute("SELECT COUNT(*) FROM daily_tasks_data")
    for row in cursor.fetchall():
        post_id = row[0]
    if (post_id > 0): #This ia used to prevent the table from deleting nothing.

        cursor.execute("SELECT creation_date FROM daily_tasks_data")
        for row in cursor.fetchall():
            creation_date = row[0]
        if (creation_date != date):
            should_refresh = True
            for number in range(1,7):
                cursor.execute(f"DELETE FROM daily_tasks_data")
    #This is used for if the table has no data at all
    if(post_id == 0):
        should_refresh = True

    conn.commit() #Applies the changes
    conn.close() #Closes the connection

    return should_refresh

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
