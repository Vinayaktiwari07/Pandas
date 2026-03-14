"""
shape - ye 2 chij return krta hai (no_of_rows, no_of_columns)

columns - ye sabhi column ka name return krta hai.
"""


import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshyam','Balram','Dhanshyam','Alok','Harsh','Aarav'],
    "Age":[28,38,49,38,28,38,48,19],
    "Salary":[50000,40000,60000,45000,55000,65000,55500,65500],
    "Performance Score":[85,90,92,93,95,96,90,91]
}


df = pd.DataFrame(data)
print(df)
print(f'Shape: {df.shape}')
print(f'Column Names: {df.columns}')