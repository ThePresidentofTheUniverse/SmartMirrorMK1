#This is used for the front-end side of the mirror.

from flask_bootstrap import Bootstrap5 #To improve the look of the application, we are using bootstrap.
from flask import Flask #Imports the required module for visuals
from flask import render_template #Allows html to be read in this project.


app = Flask(__name__)

bootstrap = Bootstrap5(app)

@app.route("/smartmirror/")
@app.route("/smartmirror/<name>")
def home(name = None):
    return render_template(
        "front_end.html",
        name=name
    )