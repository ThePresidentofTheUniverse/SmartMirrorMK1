import randomizers
#This file is used to determine what should be worn based on the current and next two hours
def recomendations(weather_rows):
    #Create a starter string that will hold the data
    line = "For this kind of weather, you should "
    #Create empty averages
    avg_temp = 0
    avg_wind = 0
    avg_rain = 0
    avg_showers = 0
    avg_snow = 0
    #Used to divide the three rows
    HOUR_DIVISION = 3

    #Add the data to the averages
    for row in weather_rows:
        avg_temp = avg_temp + row[1]
        avg_wind = avg_wind + row[3]
        avg_rain = avg_rain + row[4]
        avg_showers = avg_showers + row[5]
        avg_snow = avg_snow + row[6]
    #Divides the average
    avg_temp = avg_temp / HOUR_DIVISION
    avg_wind = avg_wind / HOUR_DIVISION
    avg_rain = avg_rain / HOUR_DIVISION
    avg_showers = avg_showers / HOUR_DIVISION
    avg_snow = avg_snow / HOUR_DIVISION

    print(avg_temp)
    print(avg_wind)
    print(avg_rain)
    print(avg_showers)
    print(avg_snow)

    #Writes line for temps
    if(avg_temp <= 0):
        line += "definitely stay inside"
    elif(avg_temp <= 30):
        line += "bundle up"
    elif(avg_temp <= 60):
        line += "dress warmly"
    elif(avg_temp <= 90):
        line += "wear shorts with a T-shirt"
    else:
        line += "stay in, drink plenty of water"

    #Writes line for wind
    if(avg_wind <= 0):
        line += ""
    elif(avg_wind <= 7):
        line += ", expect a light breeze"
    elif(avg_wind <= 18):
        line += ", expect windy conditions"
    elif(avg_wind <= 31):
        line += ", expect wind resistance"
    elif(avg_wind <= 46):
        line += ", avoid being around trees"
    else:
        line += ", seek shelter"

    #Writes line for rain and showers
    if(avg_rain <= 0.0 or avg_showers <= 0.0 ):
        line += ""
    elif(avg_rain <= 20.00 or avg_showers <= 20.00):
        line += ", be prepared for hazy surroundings"
    elif(avg_rain <= 40.00 or avg_showers <= 40.00):
        line += ", get ready for a light drizzle"
    elif(avg_rain <= 60.00 or avg_showers <= 60.00):
        line += ", grab your umbrella"
    elif(avg_rain <= 80.00 or avg_showers <= 80.00):
        line += ", throw on your rain coat and grab your umbrella"
    else:
        line += ", be prepared to get drench"

    #Writes line for snow
    if(avg_snow <= 0.0):
        line += ""
    elif(avg_snow <= 20.00):
        line += ", with low chances of snow"
    elif(avg_snow <= 40.00):
        line += ", expect some light snow"
    elif(avg_snow <= 60.00):
        line += ", get excited for a snow-day"
    elif(avg_snow <= 80.00):
        line += ", be prepared for thick snow"
    else:
        line += ", you might get blocked in by snow"

    #Generates a random number for how the recommendation should end
    ending = randomizers.daily_randomization("weather")

    match (ending):

        case 1:
            line += "."
        case 2:
            line += " and enjoy your day!"
        case 3:
            line += " and make the most out of today!"
        case 4:
            line += " and bring joy to others!"
    
    return(line)