
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("iris.csv")
X = df.iloc[:, :4].values

scaler = StandardScaler()
X = scaler.fit_transform(X)

k = int(input("Enter k: "))

centroids = X[np.random.choice(len(X), k, replace=False)]

for i in range(100):
    distances = np.linalg.norm(X[:, None] - centroids, axis=2)
    labels = np.argmin(distances, axis=1)

    centroids = np.array([
        X[labels == j].mean(axis=0) if np.any(labels == j)
        else centroids[j] for j in range(k)
    ])

print("Centroids:\n", centroids)

plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.scatter(centroids[:, 0], centroids[:, 1],
            marker='x', c='black')

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("K-Means Clustering")
plt.show()
