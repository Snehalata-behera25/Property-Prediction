import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# 1. Create sample dataset
data = {
    "area": [800, 1000, 1200, 1500, 1800,
             2000, 2200, 2500, 2800, 3000,
             900, 1300, 1600, 2100, 2700],

    "bedrooms": [2, 2, 3, 3, 3,
                 4, 4, 4, 5, 5,
                 2, 3, 3, 4, 5],

    "bathrooms": [1, 2, 2, 2, 3,
                  3, 3, 4, 4, 4,
                  1, 2, 2, 3, 4],

    "age": [10, 8, 7, 5, 6,
            4, 3, 2, 3, 1,
            12, 8, 5, 4, 2],

    "price": [30, 40, 48, 65, 75,
              90, 100, 120, 135, 150,
              32, 52, 68, 95, 130]
}

df = pd.DataFrame(data)

# 2. Select input and output
X = df[["area", "bedrooms", "bathrooms", "age"]]
y = df["price"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create ML model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# 5. Train model
model.fit(X_train, y_train)

# 6. Test model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

print("Model Training Completed!")
print("Mean Absolute Error:", mae)

# 7. Save model
joblib.dump(model, "model.pkl")

print("Model saved successfully!")