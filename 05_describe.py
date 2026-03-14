"""
.describe() - it return the complete detail of the dataset like:
count, min, max, std, avg, 25%, 50%, 75%,etc
"""

import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshyam','Balram','Dhanshyam','Alok','Harsh','Aarav'],
    "Age":[28,38,49,38,28,38,48,19],
    "Salary":[50000,40000,60000,45000,55000,65000,55500,65500],
    "Performance Score":[85,90,92,93,95,96,90,91]
}


df = pd.DataFrame(data)
print("Sample DataFrame")
print(df)
print('Descriptive Statistics')
print(df.describe())