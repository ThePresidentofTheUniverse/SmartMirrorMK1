#This is used for the front-end side of the mirror.
import os
from flask import (Flask) #Imports the required module for visuals
from routes import pages#Ports over the pages from routes.py
from routes import api#Ports over the API data/pages from routes.py
from routes import data#Ports over the data pages from routes.py

#Builds the application
def create_app(db_path):
    app = Flask(__name__)
    secret = os.urandom(12).hex()
    app.secret_key = secret #Stores the secret key so the program can function
    app.config["DB_PATH"] = db_path #Allows the routes to reach the database.

    #Grabs data and boots it up for the base page
    app.register_blueprint(pages)
    #Grabs data from the apis and boots it up
    app.register_blueprint(api)
    #Grabs the data from the program-ran operations
    app.register_blueprint(data)
    return app