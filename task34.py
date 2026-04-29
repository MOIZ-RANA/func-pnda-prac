# Group by Embarked and Sex to count passengers.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
dfnew=df.groupby(["Embarked","Sex"])["PassengerId"].sum()
print(dfnew)