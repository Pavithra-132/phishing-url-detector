from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import pickle

# simple sample dataset
data = {
    "length": [20, 60, 75, 15, 90],
    "has_at": [0, 1, 0, 0, 1],
    "https": [1, 0, 1, 1, 0],
    "dots": [2, 5, 3, 1, 6],
    "suspicious": [0, 1, 0, 0, 1],
    "label": [1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

x = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier()
model.fit(x, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved as model.pkl")