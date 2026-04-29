# Fill missing values in Cabin with "Unknown".
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.loc[(df["Age"]==20) & (df["Pclass"]==3) & (df["Survived"]==1),["Name","Age", "Pclass","Survived"]]
# print(type(newdf))
print(newdf)