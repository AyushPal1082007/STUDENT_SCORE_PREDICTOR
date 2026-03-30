from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


X = [[1.1], [2.5], [3.0], [3.2], [4.0], [4.5], [5.0], [5.5],
     [6.1], [6.9], [7.5], [8.3], [8.9], [9.2], [9.5]]

y = [17, 21, 27, 30, 35, 41, 44, 49,
     55, 62, 69, 72, 76, 78, 88]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LinearRegression()
model.fit(X_train, y_train)


accuracy = model.score(X_test, y_test) * 100
print(f"Model Accuracy: {accuracy:.2f}%")


hours = float(input("Enter number of study hours: "))
prediction = model.predict([[hours]])
print(f"Predicted Score: {prediction[0]:.2f}")
