# Find passengers who survived and paid fare > 100.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.loc[(df["Survived"]==1) & (df["Fare"]>100)]
print(newdf)