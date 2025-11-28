import pandas as pd
import matplotlib as plt
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix

import numpy as np
## load iris dataset
iris = load_iris()

# Features (X) and target (y)
X = iris.data  # numeric features
y = iris.target

df = pd.DataFrame(X, columns=iris.feature_names)
df['target'] = y
print(df.head())

#Train-test split
X_train, X_test , y_train , y_test = train_test_split(X,y,test_size=0.2 ,random_state=42)

## Train a classification model (Logistic Regression)
model = LogisticRegression(max_iter=200)
model.fit(X_train,y_train)

## – Make predictions
y_pred = model.predict(X_test)

### Evaluate the model

acc = accuracy_score(y_pred,y_test)

print(f"accuracy_score {acc}")

print("\nClassification Report:")
print(classification_report(y_test,y_pred,target_names=iris.target_names))

# Confusion matrix

cm = confusion_matrix(y_test,y_pred)
print("\nConfusion Matrix:")
print(cm)

df = pd.DataFrame(X, columns=iris.feature_names)
df['target'] = y
df['species'] = df['target'].apply(lambda i: iris.target_names[i])
plt.figure(figsize=(6, 4))

for species in df['species'].unique():
    subset = df[df['species'] == species]
    plt.scatter(
        subset['sepal length (cm)'],
        subset['sepal width (cm)'],
        label =species
    )
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal width (cm)")
plt.title("Iris dataset -Sepal length vs Width ")
plt.legend()
plt.tight_layout()
plt.show()