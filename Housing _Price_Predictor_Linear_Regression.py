## step 1 : import libraries
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error , mean_absolute_error, r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing

# dataset
data = fetch_california_housing(as_frame=True)
df = data.frame


#  Load dataset
data= fetch_california_housing(as_frame=True)
df = data.frame # pandas DataFrame

#  Split into X (features) and y (target)
X = df.drop("MedHouseVal", axis=1)
y = df["MedHouseVal"]

# Train-test split

X_train, X_test , y_train , y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)

#  Train Linear Regression model
model = LinearRegression()
model.fit(X_train,y_train)


#  Predictions
y_pred = model.predict(X_test)

#  Evaluation
mse = mean_squared_error(y_test,y_pred)
mae =mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("MSE:", mse)
print("MAE:", mae)
print("R2 Score:", r2)



print("\nFirst 5 Predictions:")
print(y_pred[:5])

print("\nFirst 5 Actual Values:")
print(y_test.iloc[:5].values)

## histogram

plt.hist(df['MedInc'])
plt.title("Income Distribution")
plt.xlabel("Median Income")
plt.ylabel("Frequency")
plt.show()

#Scatter Plot
plt.scatter(df['MedInc'], df['MedHouseVal'])
plt.title("Income vs House Price")
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.show()