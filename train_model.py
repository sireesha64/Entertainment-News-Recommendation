import pandas as pd
import pickle
from surprise import Dataset, Reader, SVD

# Load dataset
df = pd.read_csv("data/news_ratings.csv")

# Surprise reader
reader = Reader(rating_scale=(1, 5))

# Load data for Surprise
data = Dataset.load_from_df(
    df[['user_id', 'news_id', 'rating']], reader
)

# Train set
trainset = data.build_full_trainset()

# SVD model
model = SVD(
    n_factors=50,
    n_epochs=20,
    lr_all=0.005,
    reg_all=0.02
)

model.fit(trainset)

# Save model
with open("svd_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ SVD model trained and saved successfully")
