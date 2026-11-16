#Used to handle the different functions for the front-end side of things.
from flask import (Blueprint, render_template, jsonify, current_app)
from database import (weather_retrieval, philosophy_retrieval) #Pulls the sql function to retrieve the weather.
from daily_tasks import task_reader
from config import TASK_PATH

#Ussed to find and handle the templates and their css pages.
pages = Blueprint(
    "pages", __name__, template_folder="templates", static_folder="static"
)
#Allows apis to communicate and pass data into the templates.
api = Blueprint("api", __name__, url_prefix="/api")

#Default page
@pages.route("/")
def index():
    weather_data = weather_retrieval()
    quote, author = philosophy_data()
    tasks_today = daily_task_data(TASK_PATH)
    return render_template(
        "front_end.html",
        title="Smart Mirror MK1",
        weather=weather_data,
        quote=quote,
        author=author,
        task=tasks_today
    )

#Weather Forecast for now and the next two hours
@api.route("/weather")
def weather_data():
    return jsonify(weather_retrieval())

#Philosophy quote and its author
@api.route("/philosophy")
def philosophy_data():
    #Calls the data in list format and returns the relevant items from the list.
    quote, author = philosophy_retrieval()
    return quote, author

#Grabs the dictionaries of the daily tasks
@api.route("/tasks")
def daily_task_data(task_path):
    #Calls in the data in a set of dictionaries
    tasks_today = task_reader(task_path)
    return tasks_today