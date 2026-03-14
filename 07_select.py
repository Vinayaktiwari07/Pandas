"""
select - ye kisi ek row ko ya fir kisi colum ke data ko return krega or uske sath operation perform krega.

"""



import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshyam','Balram','Dhanshyam','Alok','Harsh','Aarav'],
    "Age":[28,38,49,38,28,38,48,19],
    "Salary":[50000,40000,60000,45000,55000,65000,55500,65500],
    "Performance Score":[85,90,92,93,95,96,90,91]
}

# Display the Sample DataFrame
df = pd.DataFrame(data)
print("Sample Dataframe: ")
print(df)

# Selecting single Column
print("Names (Single column return series)")
name = df['Name']
print(name)

# Selecting multiple column
subset = df[["Name", "Salary"]]
print('\nSubset with Name ans Salary')
print(subset)
