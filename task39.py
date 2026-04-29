# Create fare categories:
# Low / Medium / High Fare
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
bins=[0,50,100,150]
labels=["Low","Medium","High Fare"]
df["Category"]=pd.cut(df["Fare"],bins=bins,labels=labels)
print(df[["Name", "Fare","Category"]])
