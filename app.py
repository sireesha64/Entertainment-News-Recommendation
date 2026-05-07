import streamlit as st
import pandas as pd
from recommender import get_recommendations, df  # Import df directly to avoid redundant loading

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Entertainment News Recommender",
    page_icon="🎬",
    layout="wide"
)

# --- STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        background: linear-gradient(45deg, #FF4B2B, #FF416C);
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 25px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(255, 75, 43, 0.4);
    }
    .news-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #FF4B2B;
        margin-bottom: 15px;
    }
    .category-tag {
        background: #FF4B2B;
        color: white;
        padding: 2px 10px;
        border-radius: 10px;
        font-size: 0.8rem;
        margin-right: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("🎬 Entertainment News Recommendation System")
st.markdown("### Personalized picks just for you, powered by SVD Collaborative Filtering")
st.divider()

# --- SIDEBAR / USER SELECTION ---
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/popcorn.png", width=150)
    st.header("User Settings")
    if not df.empty:
        users = sorted(df['user_id'].unique())
        user_id = st.selectbox("👤 Select User ID", users)
        st.info(f"Showing recommendations for User {user_id}")
    else:
        st.error("Dataset not loaded. Check file paths.")

# --- RECOMMENDATIONS ---
if st.button("🚀 Get Recommendations"):
    if not df.empty:
        with st.spinner("Analyzing your preferences..."):
            recommendations = get_recommendations(user_id)

        if recommendations:
            st.subheader("🎯 Recommended for You")
            
            # Use columns for a grid layout if many recs
            for item in recommendations:
                with st.container():
                    st.markdown(f"""
                        <div class="news-card">
                            <span class="category-tag">{item['category']}</span>
                            <span style="font-size: 1.2rem; font-weight: bold;">News ID: {item['news_id']}</span>
                            <p style="margin-top: 10px; color: #b0b0b0;">
                                ⭐ Predicted Interest Score: <b>{item['rating']}</b>
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.warning("No recommendations available. Try another user.")
    else:
        st.error("System is unavailable due to missing data.")

# --- FOOTER ---
st.markdown("<br><hr><center>Built with ❤️ for Entertainment Enthusiasts</center>", unsafe_allow_html=True)
        