import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# House size (sq ft)
X = np.array([[500], [800], [1000], [1200], [1500], [1800], [2000]])
    
# House price
y = np.array([150000, 200000, 250000, 300000, 360000, 420000, 480000])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
model.fit(X_train, y_train)

new_house_size = np.array([[1600]])
predicted_price = model.predict(new_house_size)

print("Predicted price for 1600 sq ft:", predicted_price)
