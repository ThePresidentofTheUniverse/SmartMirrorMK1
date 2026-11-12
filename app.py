#This is used for the front-end side of the mirror.
import os
from flask import (Flask, render_template) #Imports the required module for visuals
from routes import pages#Ports over the pages from routes.py

#Builds the application
def create_app():
    app = Flask(__name__)
    secret = os.urandom(12).hex()
    app.secret_key = secret #Stores the secret key so the program can function

    #Grabs data and boots it up.
    app.register_blueprint(pages)
    return app