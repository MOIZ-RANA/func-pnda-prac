# Fetch crypto prices:
# Add category column (High/Medium/Low)
# Group by category and count coins
import pandas as pd
import requests
alist="bitcoin,ethereum,solana"

params={
    "ids": alist,
    "vs_currencies": "usd"
}
response=requests.get("https://api.coingecko.com/api/v3/simple/price",params)
result=response.json()
df=pd.DataFrame(result)
print(df)