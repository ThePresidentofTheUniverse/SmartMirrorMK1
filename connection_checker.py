#This function allows the other functions that use connections to call for a response.

import requests #used to grab response and data for APIs
from requests.exceptions import JSONDecodeError #Used to provide error checking for JSON problems

#takes in the URL to call and get a response
def api_calling(url):
    print(url)
    #Big try-catch statement used to verify that the link is working properly
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data #Returns the data
    except requests.exceptions.HTTPError as error: #Handles the different types of HTTP errors
        #Match case that sorts through the HTTP errors
        match(error.response.status_code):
            case 400:
                print(f"The API \"{url}\" is not functioning because of a client-side issue.")
            case 401:
                print(f"The client-side lacks proper authentication and must provide credentials for the following API: \"{url}\"")
            case 403:
                print(f"You do not have access to the following API url: \"{url}\"")
            case 404:
                print(f"The API \"{url}\" was not found!")
            case 429:
                print(f"The API \"{url}\" is making too many requests and is getting blocked!")
            case 500:
                print(f"The API \"{url}\" encountered an internal server error!")
            case 502:
                print(f"The API \"{url}\" is getting a bad gateway response server-side!")
            case 503:
                print(f"The API \"{url}\" service/server is temporarily unavailable!")
            case 504:
                print(f"The API \"{url}\" gateway timed out; server-side")
            case _:
                print(f"HTTP error for \"{url}\": ", error) #Default case for if something is not matched correctly.      
    except JSONDecodeError:
        print(f"The server for API \"{url}\" did not return valid JSON")
        return None
    except requests.exceptions.Timeout:
        print(f"The request for API \"{url}\" timed out.")
        return None
    except requests.exceptions.ConnectionError:
        print(f"Unable to connect to the following API: \"{url}\"")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Request failed for API \"{url}\": ", error)
        return None
    except ValueError:
        print(f"The following API returned invalid data: {url}")
    return None #This is used if no data has been returned.
