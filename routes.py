#Used to handle the different functions for the front-end side of things.
from flask import (Blueprint, render_template, jsonify, request)
from database import (weather_retrieval, philosophy_retrieval, tasks_update, task_add_one) #Pulls the sql function to retrieve the weather.
from daily_tasks import task_reader #Pulls the data from the yaml and organizes it
from dynamic_colors import time_switch #Grabs the initial current time.
import weather_recommendations #Used to grab weather recommendations
from alarm_clock import alarm, alarm_sound #Used to grab data for alarm clock.

#Ussed to find and handle the templates and their css pages.
pages = Blueprint(
    "pages", __name__, template_folder="templates", static_folder="static"
)
#Allows apis to communicate and pass data into the templates.
api = Blueprint("api", __name__, url_prefix="/api")
#Used for data running in program
data = Blueprint("data", __name__, url_prefix="/data")

#---------------
# DEFAULT PAGE
#---------------

#The default page that loads data on start-up
@pages.route("/")
def index():
    weather_data = weather_retrieval()
    quote, author = philosophy_data()
    tasks_today = task_reader()
    recommended = weather_recommendations.recomendations(weather_data)
    swatch = time_switch()
    alarm_time = alarm()
    return render_template(
        "front_end.html",
        title="Smart Mirror MK1",
        weather=weather_data,
        recommended=recommended,
        quote=quote,
        author=author,
        tasks=tasks_today,
        swatch=swatch,
        alarm=alarm_time
    )

#-------------------
# API ROUTES
#-------------------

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

#-------------------
# DATA ROUTES
#-------------------

#Grabs the dictionaries of the daily tasks
@data.route("/tasks")
def daily_task_data():
    return jsonify(task_reader())

#Function that recieves the data from the daily tasks list
@data.route("/tasks/process", methods=['POST'])
def task_process():
    data = request.get_json(silent=True)
    if not data or "id" not in data:
        return jsonify(error="missing id"), 400

    if "completion_progress" in data:               # checkbox or slider: set a value
        rows = tasks_update(data)
        if not rows:
            return jsonify(error="no row for this task today"), 404
        return jsonify({"id": data["id"], "progress": rows[0][0]})

    # button: one tap. The target comes from the server's own task list.
    task = next((t for t in task_reader() if t["id"] == data["id"]), None)
    if task is None:
        return jsonify(error="unknown task"), 404
    result = task_add_one(task["id"], float(task["completion"]))
    if result is None:
        return jsonify(error="no row for this task today"), 404
    return jsonify(result)


#Function that updates the color swatches
@data.route("/swatch")
def swatch_update():
    return jsonify(time_switch())

#function that allows th alarm clock to receive data
@data.route("/alarm")
def clock_check():
    return jsonify(alarm())

#function that allows javascript for clock to send data
@data.route("/alarm/play", methods=['POST'])
def clock_sound():
    alarm = request.get_json(silent=True) #Send to python program that alarm has not been silenced
    silenced = alarm_sound(alarm) #Python returns status to verify alarm is still sounding
    return silenced #Sends it straight to JS, same-day shipping

#Function that silences the alarm
@data.route("/alarm/silence", methods=['POST'])
def clock_silence():
    alarm = request.get_json(silent=True)

