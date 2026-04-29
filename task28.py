# Group passengers by Sex and calculate average age.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.groupby("Sex")["Age"].mean()
print(newdf)