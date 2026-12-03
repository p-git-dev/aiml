
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def train(x, y):
    w = np.zeros(x.shape[1])
    b = 0
    lr = 0.1

    for _ in range(2000):
        a = sigmoid(x @ w + b)
        w -= lr * (x.T @ (a - y)) / len(y)
        b -= lr * np.mean(a - y)

    return w, b


data = pd.read_csv("iris.csv")
data = data[data.species != "virginica"]

x = data.iloc[:, :4].to_numpy()
y = (data.species == "versicolor").astype(int).to_numpy()

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

w, b = train(x_train, y_train)

pred = (sigmoid(x_test @ w + b) >= 0.5).astype(int)

print("Actual       Predicted")
for a, p in zip(y_test, pred):
    print(f"{['setosa', 'versicolor'][a]:12} {['setosa', 'versicolor'][p]}")

print("Accuracy:", np.mean(pred == y_test) * 100, "%")

v=np.array(list(map(float,input("Enter attributes(4):").split()))).reshape(1,-1)
v=scaler.transform(v)
p = (sigmoid(v @ w + b) >= 0.5).astype(int)
print("Predicted:", ["setosa", "versicolor"][p[0]])