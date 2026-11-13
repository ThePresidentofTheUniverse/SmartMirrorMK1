#This script is used to allow the daily philosophy module to function.
from connection_checker import api_calling
import random #Used to generate a random number

def grab_philosophy_data():
    num = random.randrange(1, 254) #Generates a random number based on the total amount of quotes there are.
    #This grabs a random idea from the philosophy api
    philosophy_data = api_calling(f"https://philosophyapi.pythonanywhere.com/api/ideas/{num}/")

    return philosophy_data