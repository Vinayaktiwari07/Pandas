"""
head - iska use top k rows and column ko dekhne k liye hota hai
tail - iska use bottom k rows and column ko dekhne k liye hota hai

by default ye 5 hi show krta hai.
if uh want any specific no. then pass kr do.
"""

import pandas as pd

df = pd.read_csv("output1.csv")


print("Display first n rows")
print(df.head(2))


print("Display last n rows")
print(df.tail(2))