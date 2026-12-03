import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("iris.csv")
X = df.iloc[:, :4].to_numpy(dtype=float)
y = df.iloc[:, 4].to_numpy()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

classes = np.unique(y_train)
mean, var, prior = [], [], []

for c in classes:
    Xc = X_train[y_train == c]
    mean.append(Xc.mean(axis=0))
    var.append(Xc.var(axis=0) + 1e-9)
    prior.append(len(Xc) / len(y_train))

def predict(x):
    scores = []

    for i in range(len(classes)):
        p = np.log(prior[i]) - np.sum( 0.5 * np.log(2 * np.pi * var[i]) + (x - mean[i])**2 / (2 * var[i]))
        scores.append(p)

    return classes[np.argmax(scores)]

pred = np.array([predict(x) for x in X_test])
print("Accuracy:", np.mean(pred == y_test) * 100, "%")

x = np.array(input("Enter 4 features: ").split(), float)
print("Predicted Flower:", predict(x))