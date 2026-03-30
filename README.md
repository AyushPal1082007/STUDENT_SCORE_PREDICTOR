# 📚 Student Score Prediction using Linear Regression

## 📌 Project Overview

This is a simple **Machine Learning project** that predicts a student's exam score based on the number of hours they study.
The model is built using **Linear Regression** from the **Scikit-learn** library.

The program trains a model using sample data and then predicts the score when a user enters the number of study hours.

---

## 🧠 Machine Learning Concept Used

* **Supervised Learning**
* **Linear Regression**

Linear Regression finds the relationship between:

* **Input (X)** → Study Hours
* **Output (y)** → Exam Score

---

## 🛠️ Technologies Used

* Python 🐍
* Scikit-learn
* NumPy
* Train-Test Split
* Linear Regression Model

---

## 📊 Dataset

The dataset contains:

* **Study Hours (X)**
* **Student Scores (y)**

Example:

| Study Hours | Score |
| ----------- | ----- |
| 1.1         | 17    |
| 2.5         | 21    |
| 3.0         | 27    |
| 4.5         | 41    |
| 5.5         | 49    |
| 7.5         | 69    |
| 9.5         | 88    |

---

## ⚙️ How the Model Works

1️⃣ The dataset is split into **training data** and **testing data** using `train_test_split`.

2️⃣ A **Linear Regression model** is created.

3️⃣ The model is trained using:

```
model.fit(X_train, y_train)
```

4️⃣ Model performance is checked using:

```
model.score(X_test, y_test)
```

5️⃣ The user enters the number of **study hours**.

6️⃣ The model predicts the **expected exam score**.

---

## ▶️ How to Run the Project

### Step 1: Install required libraries

```bash
pip install scikit-learn
```

### Step 2: Run the Python file

```bash
python project.py
```

### Step 3: Enter study hours

Example:

```
Enter number of study hours: 6
```

Output:

```
Predicted Score: 56.32
```

---

## 📈 Model Accuracy

The model accuracy is calculated using:

```
model.score(X_test, y_test)
```

Example output:

```
Model Accuracy: 95.23%
```

---

## 📌 Project Features

✔ Simple Machine Learning Project
✔ Uses Linear Regression
✔ User Input Prediction
✔ Train-Test Data Split
✔ Accuracy Calculation

---

## 🚀 Future Improvements

* Use a **larger dataset**
* Add **data visualization using Matplotlib**
* Build a **web interface using Flask or Streamlit**
* Deploy the model online

---

## 👨‍💻 Author

**Ayush Pal**

---

⭐ If you like this project, consider giving it a star on GitHub!
