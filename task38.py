# Categorize passengers into age groups:
# Child
# Adult
# Senior
import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
bins=[0,30,60,100]
labels=["child","Young","Old"]
df["Age_Group"]=pd.cut(df["Age"],bins=bins,labels=labels)
print(df[["Name","Age","Age_Group"]])
                  