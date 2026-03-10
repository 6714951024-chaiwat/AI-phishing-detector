import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = {
    "url_length":[20,120,30,150,50],
    "has_https":[1,0,1,0,1],
    "has_dash":[0,1,0,1,0],
    "label":[0,1,0,1,0]
}

df = pd.DataFrame(data)

X = df[["url_length","has_https","has_dash"]]
y = df["label"]

model = RandomForestClassifier()
model.fit(X,y)

pickle.dump(model,open("model.pkl","wb"))

print("Model created successfully")