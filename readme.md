#  🩺  RecommendationSystem — Disease Prediction from Symptoms
 
> 🤖 A Flask web application that predicts a probable disease from a list of user-provided symptoms, using a trained Support Vector Classifier (SVC). Along with the predicted disease, the app returns a description 📝 and recommended precautions ⚠️.
 
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.3-000000?logo=flask&logoColor=white)
![scikit--learn](https://img.shields.io/badge/scikit--learn-1.6.1-F7931E?logo=scikitlearn&logoColor=white)
 
---
 
## ⚙️ How It Works
 
1. 💬 The user submits a comma-separated list of symptoms through the web form.
2. 🔢 Symptoms are converted into a binary feature vector (one-hot style) matching the columns used during training.
3. 🧠 A pre-trained `SVC` model (loaded from `models/svc.pkl`) predicts the disease.
4. 📋 The app looks up the disease's description and precautions from the dataset and displays them alongside the prediction.
---
 
## 📁 Project Structure
 
```
RecommendationSystem/
├── datasets/               # CSV data: symptoms, descriptions, precautions
│   ├── dataset.csv
│   ├── symptom_Description.csv
│   └── symptom_precaution.csv
├── models/                 # Trained ML model(s)
│   └── svc.pkl
├── notebook/                # Jupyter notebooks used for training/exploration
│   └──RecommendationSystem.ipynb
├── static/                  # image for the web app
├── templates/                # HTML templates (index, about, developer)
│   ├── index.html
│   ├── about.html
│   └── developer.html
├── .gitignore
├── main.py                   # Flask application entry point
├── requirements.txt
└── README.md
```
 
---
 
## 🛠️ Requirements
 
- 🐍 Python 3.9+
- Dependencies listed in `requirements.txt`:
  - 🔢 numpy
  - 🐼 pandas
  - 🤖 scikit-learn==1.6.1
  - 🌶️ flask==3.1.3
---
 
## 📥 Setup & Installation
 
1. 📂 Clone the repository:
```bash
   git clone https://github.com/zakariae-67/Recommendation-System
   cd Recommendation-System
```
 
2. 🧪 Create and activate a virtual environment:
```bash
   python -m venv .venv    
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
```
 
3. 📦 Install dependencies:
```bash
   pip install -r requirements.txt
```
 
4. ✅ Make sure the following files exist (they are required at startup):
   - `datasets/dataset.csv`
   - `datasets/symptom_Description.csv`
   - `datasets/symptom_precaution.csv`
   - `models/svc.pkl`
---
 
## ▶️ Running the App
 
```bash
python main.py
```
 
🌐 The app runs in debug mode by default and will be available at:
```
http://127.0.0.1:5000/
```
 
---
 
## 🧭 Routes
 
| Route         | Method    | Description                              |
|---------------|-----------|-------------------------------------------|
| `/` 🏠        | GET       | Home page with the symptom input form     |
| `/predict` 🔍 | GET, POST | Predicts disease from submitted symptoms  |
| `/about` ℹ️   | GET       | About page                                |
| `/developer` 👨‍💻 | GET   | Developer/credits page                    |
 
---
 
## 💡 Usage Example
 
On the home page, enter symptoms separated by commas, e.g.:
 
```
itching, skin_rash, nodal_skin_eruptions
```
 
✨ The app will return the predicted disease, a short description, and recommended precautions.
 
---
 
## 📝 Notes
 
- ⚠️ Symptom names entered must match the column names used during training (as found in `datasets/dataset.csv`).
- 🔄 The model is loaded once at startup from `models/svc.pkl`; retrain and re-export the model if the dataset changes.

---

## 👤 Author

**Moussaoui Zakariae**

[![GitHub](https://img.shields.io/badge/GitHub-zakariae--67-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/zakariae-67)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Zakariae%20Moussaoui-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/zakariae-moussaoui)
[![X](https://img.shields.io/badge/X-%40M__Dexter__1-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/M_Dexter_1)

---
 
<p align="center">Made with ❤️ and 🐍 Python</p>