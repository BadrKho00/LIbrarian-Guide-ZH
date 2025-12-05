import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from src.inference import RecommendationService

# Page setup
st.set_page_config(page_title="Lazy Librarian", page_icon="📚", layout="centered")

st.title("📚 Lazy Librarian")
st.caption("Smart Book Recommendations Made Simple")

# Initialize model
service = RecommendationService()

mode = st.radio("Choose a mode:", ["Recommend for User", "Find Similar Books"], horizontal=True)

user_input = st.text_input("Enter User ID or Book ID")
k = st.number_input("Top-K Recommendations", min_value=5, max_value=20, value=10)

if st.button("Get Recommendations 🚀"):
    if not user_input.isdigit():
        st.error("Please enter a number.")
    else:
        id_val = int(user_input)
        if mode == "Recommend for User":
            df = service.recommend_for_user(id_val, k)
        else:
            df = service.recommend_similar_items(id_val, k)

        st.subheader("Recommendations")

        if df.empty:
            st.warning("No recommendations found.")
        else:
            st.dataframe(df)
