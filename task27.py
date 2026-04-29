# Drop rows where Fare is missing.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf= df.dropna(subset=["Cabin"])
print(newdf.head(20))