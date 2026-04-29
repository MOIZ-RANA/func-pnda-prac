# Find female passengers in 1st class.
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.loc[(df["Sex"]=="female") & (df["Pclass"]==1)]
print(newdf)