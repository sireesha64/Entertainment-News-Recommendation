import pandas as pd
import pickle
import os
import surprise  # Essential for unpickling the model correctly

# Get current directory to build absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "svd_model.pkl")
DATA_PATH = os.path.join(BASE_DIR, "data", "news_ratings.csv")

# Load trained model safely
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
else:
    model = None
    print(f"Error: Model file not found at {MODEL_PATH}")

# Load data safely
if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
    # Create a mapping for news_id to category (taking the most frequent category for consistency)
    news_metadata = df.groupby('news_id')['category'].agg(lambda x: x.mode()[0]).to_dict()
else:
    df = pd.DataFrame()
    news_metadata = {}
    print(f"Error: Data file not found at {DATA_PATH}")

def get_recommendations(user_id, top_n=5):
    if model is None or df.empty:
        return []

    all_news = df['news_id'].unique()
    seen_news = df[df['user_id'] == user_id]['news_id'].unique()

    # Efficiently find unseen news
    unseen_news = list(set(all_news) - set(seen_news))

    predictions = []
    for news_id in unseen_news:
        pred = model.predict(user_id, news_id)
        category = news_metadata.get(news_id, "Unknown")
        predictions.append({
            "news_id": news_id,
            "category": category,
            "rating": round(pred.est, 2)
        })

    # Sort by rating
    predictions.sort(key=lambda x: x["rating"], reverse=True)
    return predictions[:top_n]


