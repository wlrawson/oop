from unittest.mock import inplace

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data01.csv")

x = df["median_house_value"].mean()
print("Mean:", x)

y = df["median_house_value"]
for y in df.data01.csv:

    if df.loc[y, "total_rooms"] > 500:
        df.replace[y ,inplace==True]

z = df["total_rooms"]
for z in df.data01.csv:
    print(z, )


for z in df.data01.csv:
    if df.loc[z, "housing_median_age"] < 25:
        df.loc[x, "housing_median_age"] =df.mean(x)

