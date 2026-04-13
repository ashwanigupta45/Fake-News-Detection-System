import pandas as pd

fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

fake['label'] = 'FAKE'
true['label'] = 'REAL'

data = pd.concat([fake, true])

data.to_csv("news.csv", index=False)

print("Combined dataset created!")

fake = pd.read_csv(r"C:\Users\ashwa\Downloads\Fake.csv")
true = pd.read_csv(r"C:\Users\ashwa\Downloads\True.csv")