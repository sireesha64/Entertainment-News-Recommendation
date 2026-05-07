# 🎬 Entertainment News Recommendation System

A personalized news recommendation engine built with **Python**, **Streamlit**, and **Scikit-Surprise**. This project uses Collaborative Filtering (SVD) to suggest entertainment news articles to users based on their historical preferences.

## ✨ Features
- **SVD Collaborative Filtering**: Predicts user ratings for unseen news articles.
- **Premium UI**: Modern Streamlit dashboard with a dark theme and vibrant aesthetics.
- **Category-Aware**: Displays news categories (Movies, Celebrities, TV Shows, etc.) for better context.
- **Efficient & Robust**: Optimized data loading and error handling for missing files.

## 🛠️ Tech Stack
- **Frontend**: Streamlit
- **ML Engine**: Scikit-Surprise (SVD)
- **Data Manipulation**: Pandas
- **Serialization**: Pickle

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Setup & Installation
Clone the repository and install the dependencies:
```bash
pip install -r requirements.txt
```

### 3. Training the Model
If the `svd_model.pkl` is missing, you can train it using the provided script:
```bash
python train_model.py
```

### 4. Running the Application
You can launch the app using the batch file or the command line:
- **Windows**: Double-click `run.bat`
- **Manual**: `streamlit run app.py`

## 📂 Project Structure
- `app.py`: Main Streamlit application.
- `recommender.py`: Core recommendation logic and model loading.
- `train_model.py`: Script to train and save the SVD model.
- `data/`: Contains the `news_ratings.csv` dataset.
- `svd_model.pkl`: Serialized model file.
- `requirements.txt`: List of Python dependencies.

---
Built with ❤️ for Entertainment News enthusiasts.
