import pandas as pd

# read data from file into a dataframe

df = pd.read_csv("file_name.extension_name(csv)")
df = pd.read_excel("file_name.extension_name(xlsx)")
df = pd.read_json("file_name.extension_name(json)")

print(df)