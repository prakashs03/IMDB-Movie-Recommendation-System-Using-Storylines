import pandas as pd
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# Download stopwords
nltk.download("stopwords")
stop_words = stopwords.words("english")

# Load scraped CSV
df = pd.read_csv("data/movies_2024.csv")

# Preprocess storyline
def clean_text(text):
    if pd.isna(text):
        return ""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = " ".join([word for word in text.split() if word not in stop_words])
    return text

df["storyline_clean"] = df["storyline"].apply(clean_text)

# Save cleaned CSV
df.to_csv("data/movies_cleaned_50.csv", index=False)
print(f"Saved cleaned dataset to data/movies_cleaned_50.csv")

# TF-IDF and similarity
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(df["storyline_clean"])
cos_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Recommendation function
def get_recommendations(title, top_n=5):
    if title not in df["title"].values:
        print(f"Movie '{title}' not found in dataset.")
        return []
    idx = df.index[df["title"] == title][0]
    sim_scores = list(enumerate(cos_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]  # skip itself
    recommended = [(df["title"][i], score) for i, score in sim_scores]
    return recommended

# Example usage
if __name__ == "__main__":
    query_movie = df["title"].iloc[0]  # first movie by default
    print(f"Recommendations for: {query_movie}")
    for rec_title, score in get_recommendations(query_movie):
        print(f"- {rec_title} (Score: {score:.3f})")
