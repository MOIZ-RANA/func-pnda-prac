# Find passengers with no siblings/spouses (SibSp == 0).
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.loc[(df["SibSp"]==0)]
print(newdf)