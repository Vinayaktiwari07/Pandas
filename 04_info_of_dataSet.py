"""
.info() - ye data set ka complete information return krta hai jaise:
size, data type, ther's null value present or not, colum name, no. of rows and column, etc.
"""


import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshayam'],
    "Age":[10,20,30],
    "City":['Nagpur','Mumbai','Delhi']
}

df = pd.DataFrame(data)

print('Displaying the info of the data set: ')
print(df.info())