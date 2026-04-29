# Fetch weather for multiple cities:
# Some invalid city names included
# Use try/except to skip invalid ones
# Store valid results in DataFrame
import requests
import pandas as pd
cities=["Multan","Lahore","abc", "Karachi"]
alist=[]
for city in cities:
    params={
        "key": "b91949b8a95b4b52bf7130520262404",
        "q": city
    }
    try:
        response=requests.get("http://api.weatherapi.com/v1/current.json",params)
        result=response.json()
        if "error" in result:
            print(f" Skipping {city}:{result["error"]["message"]}")
            continue
        adict={
            "Name":result["location"]["name"],
            "Country":result["location"]["country"],
            "Temperature":result["current"]["temp_c"],
            "Humidity":result["current"]["humidity"]
        }
        alist.append(adict)
    except Exception as e:
        print(f"Connection or Logic issue for {city}: {e}")
df=pd.DataFrame(alist)
print(df)