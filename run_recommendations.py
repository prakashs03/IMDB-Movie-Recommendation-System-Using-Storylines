import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
import re

# Download stopwords
nltk.download("stopwords")
stop_words = stopwords.words("english")

# Load cleaned dataset
df = pd.read_csv("data/movies_cleaned_50.csv")

# Preprocess text function
def clean_text(text):
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = " ".join([word for word in text.split() if word not in stop_words])
    return text

# TF-IDF Vectorizer
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(df["storyline_clean"])

# Recommendation function
def get_recommendations_by_storyline(user_storyline, top_n=5):
    user_storyline_clean = clean_text(user_storyline)
    user_vec = tfidf.transform([user_storyline_clean])
    cos_sim = cosine_similarity(user_vec, tfidf_matrix).flatten()
    sim_scores = list(enumerate(cos_sim))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[:top_n]
    recommended = [(df["title"][i], df["storyline"][i], score) for i, score in sim_scores]
    return recommended

# User input
user_input = input("Enter a movie name or a storyline: ").strip()

# Check if input is a movie title
if user_input in df["title"].values:
    # Use the movie's storyline for recommendations
    user_storyline = df.loc[df["title"] == user_input, "storyline"].values[0]
else:
    # Use the input directly
    user_storyline = user_input

# Get recommendations
recommendations = get_recommendations_by_storyline(user_storyline, top_n=5)

# Display results
print("\nTop 5 recommended movies based on storyline:\n")
for title, storyline, score in recommendations:
    print(f"- {title} (Score: {score:.3f})")
    print(f"  Storyline: {storyline}\n")
