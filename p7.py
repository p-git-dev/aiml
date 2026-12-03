import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
df = pd.read_csv("iris.csv")
X = df.iloc[:, :4].to_numpy(dtype=float)
y = df.iloc[:, 4].to_numpy()

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# KNN
def predict(x, k=3):
    dist = np.sqrt(np.sum((X_train - x)**2, axis=1))
    idx = np.argsort(dist)[:k]
    neighbors = y_train[idx]

    return pd.Series(neighbors).mode()[0]

# Prediction
pred = np.array([predict(x) for x in X_test])

# Accuracy
print("Accuracy:", accuracy_score(y_test, pred) * 100, "%")

# Confusion Matrix
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))

# User input
x = np.array(input("Enter 4 features: ").split(), float)
print("Predicted Flower:", predict(x))
