# Group by Pclass and find:
# Average Age
# Average Fare
# Passenger Count
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
dfnew=df.groupby("Pclass").agg({"Age":"mean","Fare":"mean","PassengerId":"sum"})
print(dfnew)