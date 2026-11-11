#This includes the functions for the weather checker module
from connection_checker import api_calling #Custom function for checking connections that I created.

def grab_data():

    ipv4 = api_calling("https://api.ipify.org") #Grabs the public ip from the device.
    
    data = api_calling("https://api.open-meteo.com/v1/forecast?latitude={}&longitude={}&hourly=temperature_2m,cloud_cover,wind_speed_10m,rain,showers,snowfall,is_day,wind_direction_10m,uv_index&current=is_day,showers,snowfall,rain,cloud_cover,wind_speed_10m,wind_direction_10m,temperature_2m&forecast_days=1&wind_speed_unit=mph&precipitation_unit=inch")

    return ipv4