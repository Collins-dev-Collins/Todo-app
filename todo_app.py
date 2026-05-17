#random activity generator

# use requests to get api
import requests
#try-except check for error and avoid code from crashing
try:
    # store url to use in requests
    url ="https://bored-api.appbrewery.com/random"
    
    # request api from this url page
    response = requests.get(url)

    #check status response 
    print(response.status_code)

    #code will run if status show 200 else it prints an error
    if response.status_code == 200:
        data = response.json()
        print(data["activity"]) 
    else:
        print("API error")  
except Exception as e:
    print("Error: ",e)
    