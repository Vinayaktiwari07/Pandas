"""
filter - yaha pr hm ek condition dete hai or operation krte hai.

"""


import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshyam','Balram','Dhanshyam','Alok','Harsh','Aarav'],
    "Age":[28,38,49,38,28,38,48,19],
    "Salary":[50000,40000,60000,45000,55000,65000,55500,65500],
    "Performance Score":[85,90,92,93,95,96,90,91]
}


df = pd.DataFrame(data)

high_salary = df[df['Salary'] > 50000]
print('Employees with salary > 50000')
print(high_salary)

# Filtering rows salary > 50k & age > 30
filtered = df[(df['Age'] > 30) & (df['Salary'] > 50000)]
print(f'Employee list Age > 30 + Salary > 50000')
print(filtered)