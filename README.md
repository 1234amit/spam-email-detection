# 📧 Spam Email Detection System

A **Machine Learning Web Application** that detects whether an email message is **Spam** or **Not Spam (Ham)** using **Python, Pandas, NumPy, Scikit-learn, and Flask**.

This project demonstrates the complete **Machine Learning workflow** including:

* Data analysis
* Text preprocessing
* Model training
* Model evaluation
* Model deployment using Flask

---

# 🚀 Project Features

✅ Spam vs Ham email classification
✅ Machine Learning model using **Naive Bayes**
✅ Text vectorization using **CountVectorizer**
✅ Data analysis with **Pandas & NumPy**
✅ Data visualization with **Matplotlib**
✅ Web interface using **Flask**
✅ Real-time prediction from user input

---

# 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Flask
* HTML / CSS

---

# 📂 Project Structure

```
spam_email_detector
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── spam_email_demo_dataset.xlsx
│
├── templates
│     └── index.html
│
└── train_model.py
```

---

# 📊 Machine Learning Workflow

### 1️⃣ Data Loading

The dataset is loaded using **Pandas**.

### 2️⃣ Data Exploration

Basic analysis such as:

* checking missing values
* label distribution

### 3️⃣ Data Visualization

Using **Matplotlib** to visualize spam vs ham distribution.

### 4️⃣ Text Vectorization

Email text is converted into numerical features using:

```
CountVectorizer
```

### 5️⃣ Train/Test Split

```
80% Training Data
20% Testing Data
```

### 6️⃣ Model Training

Algorithm used:

```
Multinomial Naive Bayes
```

### 7️⃣ Model Evaluation

Accuracy is calculated using:

```
accuracy_score
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/your-username/spam-email-detector.git
```

Move into the project folder:

```
cd spam-email-detector
```

Install required libraries:

```
pip install pandas numpy matplotlib scikit-learn flask
```

---

# ▶️ Run the Application

Start the Flask server:

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

# 💻 Example

Input Email:

```
Congratulations! You won a free lottery
```

Prediction:

```
Spam Email
```

Input Email:

```
Let's meet tomorrow for the project discussion
```

Prediction:

```
Not Spam Email
```

---

# 📈 Future Improvements

* NLP text preprocessing (stopwords removal, stemming)
* TF-IDF vectorization
* Deep learning model
* Email API integration
* Cloud deployment (Render / Heroku)

---

# 🎯 Project Purpose

This project is created for **learning Machine Learning and building a portfolio project** for:

* Data Analyst
* Machine Learning Engineer
* Python Developer

---

# 👨‍💻 Author

**Amit Kumar Goswami**

Python Developer | Data Analysis Enthusiast

---

⭐ If you like this project, consider giving it a **star** on GitHub!
