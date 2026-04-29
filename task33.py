# Group by Sex and Pclass together and calculate average fare.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
dfnew=df.groupby(["Sex","Pclass"])["Fare"].mean()
print(dfnew)