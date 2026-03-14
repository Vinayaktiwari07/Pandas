import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshayam'],
    "Age":[10,20,30],
    "City":['Nagpur','Mumbai','Delhi']
}

df = pd.DataFrame(data)
# print(df)

# df.to_csv("output1.csv", index=False)
# df.to_excel("output2.xlsx", index=False)
df.to_json("output3.json", index=False)
