#This file is used to store all of the randomization functions that are present in this project.
import datetime
import random
from datetime import date

#Used for the random philosophy data grabbing.
def philosophy_randomization():
        num = random.randrange(1, 254) #Generates a random number based on the total amount of quotes there are.
        return num

#Used to handle randomization daily
def daily_randomization(section):

    match(section):

        case "philosophy": #used for grabbing daily philosophy quotes
            random.seed(str(datetime.date.today()))
            number = random.randrange(1,15)
            return(number)
        case "philosophy_replace":
            random.seed(str(datetime.datetime.now()))
            number = random.randrange(1,15)
            return(number)
        case "tasks": #used for grabbing a set of daily tasks.
            #random.seed(str(datetime.date.today()))
            number = random.randrange(1,15)
            return number
        case "true_random_task":
            number = random.randrange(1,6)
            return number
        case "weather": #Used to give a random at the end of a weather recommendation
              number = random.randrange(1,4)
              return number
        case _: #Defaults to one if there is a section not included.
            number = random.randrange(1,1) 
            return number


def daily_sample(section, population, k, today=None):
    today = today or date.today().isoformat()
    rng = random.Random(f"{section}-{today}")   # string seed: same result on every run
    return rng.sample(population, k)