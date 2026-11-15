#This script is used to allow the daily philosophy module to function.
from connection_checker import api_calling
from randomizers import philosophy_randomization

def grab_philosophy_data():
    num = philosophy_randomization()
    #This grabs a random idea from the philosophy api
    philosophy_data = api_calling(f"https://philosophyapi.pythonanywhere.com/api/ideas/{num}/")

    return philosophy_data