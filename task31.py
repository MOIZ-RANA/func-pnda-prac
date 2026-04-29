# Group by Sex and calculate survival rate.
import pandas as pd
import numpy as np
df=pd.read_csv("Titanic-Dataset.csv")
dfnew=df.groupby("Sex")["Survived"].mean()
print(dfnew)