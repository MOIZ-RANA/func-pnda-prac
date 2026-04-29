# Fill missing values in Cabin with "Unknown".
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df["Cabin"].fillna("Unknown")
print(newdf)