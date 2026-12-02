#This includes the functions for the weather checker module
from connection_checker import api_calling #Custom function for checking connections that I created.

def grab_data():

    ipv4JSON = api_calling("https://api.ipify.org?format=json") #Grabs the public ip from the device.
    if(ipv4JSON is not None):
        ipv4 = ipv4JSON["ip"] #Grabs relevant data from JSON
        location = api_calling(f"http://ip-api.com/json/{ipv4}")#Grabs the lat and lon of the public IP address
        if (location is None): #Prevents API from failing program
            weather_data = None
            print("Failed to grab location data [LAT, LON], weather was not obtained.")
            return weather_data
        lat, lon = location["lat"], location["lon"]#Separates them into their correct values
        #This grabs the weather data that needs to be returned.
        weather_data = api_calling(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,cloud_cover,wind_speed_10m,rain,showers,snowfall,wind_direction_10m,uv_index&current=showers,snowfall,rain,cloud_cover,wind_speed_10m,wind_direction_10m,temperature_2m&forecast_days=2&wind_speed_unit=mph&precipitation_unit=inch&temperature_unit=fahrenheit")
    else: #This is used to prevent the program from crashing if it cannot return ip data.
        weather_data = None
        print("Failed to grab ipv4 data, weather was not obtained.")
    return weather_data