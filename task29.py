# Group passengers by Pclass and calculate average fare
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.groupby("Pclass")["Fare"].mean()
print(newdf)