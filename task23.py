import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.fillna(df["Age"].mean())
newdf=newdf["Age"]
print(newdf)
