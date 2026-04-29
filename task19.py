# Fill missing values in Age with the mean age.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")

newdf=df[["Name","Age"]]
print(newdf)
# asdf=newdf.fillna(newdf["Age"].mean())
# print(asdf)
