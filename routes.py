#Used to handle the different functions for the front-end side of things.
from flask import (session, Blueprint, render_template, redirect, request)

#Ussed to find and handle the templates and their css pages.
pages = Blueprint(
    "pages", __name__, template_folder="templates", static_folder="static"
)

#Default page
@pages.route("/")
def index():
    return render_template(
        "front_end.html",
        title="Smart Mirror MK1",
        test="This is how data is passed through."
    )
