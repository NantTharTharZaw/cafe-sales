# type Annotation

# age: int = 20
# name: str = "aung"

# def clean_name(name:str):
#     return name.capitalize()

# print = clean_name("aung")


import pandas as pd

test = pd.DataFrame({
    "sample":["mango",233,"apple  ","  "],
})
for column in test.columns:
    blank_count = test[column]
    
    print(type(blank_count))

for column in test.columns:
    blank_count = test[column].str.strip()
    
    print(blank_count)
    
for column in test.columns:
    blank_count = test[column].str.strip().eq("").sum()
    
    print(test[column].str.strip().eq("").sum())
