# Fetch country data from API:
# Group countries by region
# Calculate average population per region
import requests
import pandas as pd
params={
    "fields": "name,region,population"
}
response=requests.get("https://restcountries.com/v3.1/all",params)
result=response.json()
df=pd.json_normalize(result)
# newdf=df["population"].mean()
newdf=df.groupby("region")["population"].mean()
print(newdf)
    # adict={
    #     "Name":result["location"]["name"],
    #     "Country":result["location"]["country"],
    #     "Temperature":result["current"]["temp_c"],
    #     "Humidity":result["current"]["humidity"]
    # }

# df=pd.DataFrame(alist)
# newdf