import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
import re

# --------------------------
# Streamlit page config
# --------------------------
st.set_page_config(page_title="IMDb 2024 Movie Recommendation", layout="wide")
st.title("IMDb 2024 Movie Recommendation System")
st.write("Type a movie name or a storyline to get the top 5 recommended movies.")

# --------------------------
# Download stopwords
# --------------------------
nltk.download("stopwords")
stop_words = stopwords.words("english")

# --------------------------
# Load dataset
# --------------------------
df = pd.read_csv("data/movies_cleaned_50.csv")

# --------------------------
# Preprocess text
# --------------------------
def clean_text(text):
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = " ".join([word for word in text.split() if word not in stop_words])
    return text

# --------------------------
# TF-IDF and similarity
# --------------------------
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(df["storyline_clean"])

def get_recommendations(user_input, top_n=5):
    # If input is a movie title in dataset, use its storyline
    if user_input in df["title"].values:
        user_storyline = df.loc[df["title"] == user_input, "storyline"].values[0]
    else:
        user_storyline = user_input

    user_vec = tfidf.transform([clean_text(user_storyline)])
    cos_sim = cosine_similarity(user_vec, tfidf_matrix).flatten()
    sim_scores = list(enumerate(cos_sim))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[:top_n]
    recommended = [(df["title"][i], df["storyline"][i], score) for i, score in sim_scores]
    return recommended

# --------------------------
# Streamlit input box
# --------------------------
user_input = st.text_area("Enter a movie name or storyline:", height=100)

if st.button("Get Recommendations"):
    if user_input.strip() == "":
        st.warning("Please enter a movie name or storyline.")
    else:
        recommendations = get_recommendations(user_input, top_n=5)
        st.subheader("Top 5 Recommended Movies:")
        for i, (title, storyline, score) in enumerate(recommendations, 1):
            st.markdown(f"**{i}. {title} (Score: {score:.3f})**")
            st.write(f"{storyline}")
            st.markdown("---")
