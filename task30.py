# Group by Embarked and count total passengers.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
dfnew=df.groupby("Embarked")["PassengerId"].sum()
print(dfnew)