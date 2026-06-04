# ❤️ Heart Disease Prediction App

A machine learning web application built with **Flask** and **RandomForestClassifier** to predict the likelihood of heart disease based on patient health data.

---

## 🚀 Features
- Trains a model using the **heart.csv** dataset
- Web form for entering patient details (Age, Sex, Chest Pain Type, etc.)
- Predicts **Heart Disease Detected ❤️** or **No Heart Disease 💚**
- Runs locally, on your phone, or deployed online
- Styled with CSS for a clean, user-friendly interface

---

## 📂 Project Structure
heart_app/
│── app.py              # Flask web app
│── train_model.py      # Model training script
│── heart.csv           # Dataset
│── model.pkl           # Saved trained model
│── templates/
│    └── index.html     # Web form
│── static/
└── style.css      # Styling

Code

---

## 🛠 Installation & Setup

1. Clone the repo:
   git clone https://github.com/June-del/heart_app.git
   cd heart_app
   
3. Create a virtual environment:
python -m venv venv
.\venv\Scripts\activate

5. Install dependencies:
pip install -r requirements.txt

7. Train the model:
python train_model.py

9. Run the app:
python app.py

11. Open in browser:
http://127.0.0.1:5000

📱 Run on Phone
Connect your phone to the same Wi‑Fi as your computer
Use the IP shown in Flask logs (e.g., http://192.168.137.99:5000)
