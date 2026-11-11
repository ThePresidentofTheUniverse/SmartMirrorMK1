#This function allows the other functions that use connections to call for a response.

import requests #used to grab response and data for APIs

#takes in the URL to call and get a response
def api_calling(url):
    #Big try-catch statement used to verify that the link is working properly
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response
        return data #Returns the data
    except requests.exceptions.HTTPError as error: #If there are different HTTP errors
        if error.response.status_code == 404:
            print(f"The API \"{url}\" was not found!")
        else:
            print(f"HTTP error for \"{url}\": ", error)
    except requests.exceptions.Timeout:
        print(f"The request for API \"{url}\" timed out.")
    except requests.exceptions.ConnectionError:
        print(f"Unable to connect to the following API: \"{url}\"")
    except requests.exceptions.RequestException as error:
        print(f"Request failed for API \"{url}\": ", error)
    except ValueError:
        print(f"The following API returned invalid data: {url}")
    return None #This is used if no data has been returned.
