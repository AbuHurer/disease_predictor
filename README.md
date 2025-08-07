# Disease Outcome Prediction App

This project uses machine learning to predict disease outcomes based on patient symptoms and demographic data.  
It includes:

- **Backend API:** Flask app serving the trained model
- **Machine Learning Model:** Trained using scikit-learn on your dataset
- **Frontend:** React JS (Vite) app for user interaction
- **Streamlit App:** Easy-to-use web interface for quick local predictions

## 🧠 1. Model Building & Training

Machine learning is used to predict the patient’s "Outcome Variable" based on symptoms and demographic factors.

- **ML Algorithm:** Random Forest
- **Preprocessing:** Label encoding for categorical features
- **Model Files:**  
    - `disease_outcome_model.joblib` (trained model)  
    - `label_encoders.joblib` (label encoders for consistent encoding/decoding)
- See `app.py` and Streamlit for usage.

## 🛠️ 2. Backend: Flask API

A lightweight Flask server exposes the trained model as a REST API.

- **Endpoint:** `/api/predict` (POST)
- **Input:** Patient data (JSON)
- **Output:** JSON with prediction (0 or 1)
- **CORS enabled** for frontend integration.

#### _Run the API locally:_
```sh
pip install flask flask-cors scikit-learn pandas joblib
python app.py
# ⚡ API runs at http://localhost:5000
```

## 💻 3. Frontend: React

User-friendly site for medical professionals and patients.

- **Developed with:** React + Vite
- **Features:**  
    - Patient data entry form  
    - Displays outcome predictions  
    - Shows EDA/charts/statistics (optional)
- **Integration:** Connects to Flask API (see `/src/services/api.js`)
- **Config:** Change API URL in `.env` as needed

#### _Run the React app:_
```sh
npm install
npm run dev
# 🌐 App runs at http://localhost:5173
```

## 🚀 4. Streamlit App

For direct prediction and demos.

- Dropdowns & number inputs for feature entry
- Instantly runs predictions using your model

#### _Run Streamlit interface:_
```sh
pip install streamlit scikit-learn pandas joblib
streamlit run app.py
# Opens your browser for local interaction
```

## 🗂️ Folder Structure

```
project-root/
├── backend-api/
│   ├── app.py
│   ├── disease_outcome_model.joblib
│   ├── label_encoders.joblib
│   └── requirements.txt
├── disease-prediction-frontend/
│   ├── (React app files)
│   └── .env
├── streamlit-app/
│   └── app.py
└── README.md
```

## 📦 Requirements

- Python 3.8+
- Node.js & npm (for frontend)
- See `requirements.txt` (backend/Streamlit) and use `npm install` (frontend)

## 🖥️ Usage Example

1. **Start Flask API:**  
   `python app.py`
2. **Start React Frontend:**  
   `npm run dev`
3. **Visit in browser:**  
   Go to http://localhost:5173  
   Enter patient data and view predictions!
4. **Optional:** Try `streamlit run app.py` for a quick, local UI

## 📝 Customization

- Update model/features as your dataset changes
- Tweak UI fields, charts, theme (in React app)
- Expand API as needed (batch predictions, explanations, admin endpoints)

## 🤝 Credits

- Model & backend: scikit-learn, Flask
- Web frontend: React, Vite
- UI & prediction demo: Streamlit

## 📢 License

MIT License (or as suits your organization)

Enjoy predicting disease outcomes with machine learning!  
Let us know if you need more features or support.

**Edit and expand as needed for your team!**
