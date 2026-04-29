import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
newdf=df.loc[[886,729,500],"Name":"Embarked"]

print(newdf)