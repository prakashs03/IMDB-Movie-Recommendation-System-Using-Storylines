# IMDb 2024 Movie Recommendation System

## Project Overview
This project is an **interactive movie recommendation system** that allows users to find the top 5 movies based on a given storyline or by selecting a movie from IMDb 2024 releases. The system uses **NLP techniques** and **cosine similarity** to provide accurate recommendations.

---

## Approach

### 1. Data Scraping and Storage
- **Data Source:** IMDb Movies page for 2024.
- **Scraping Method:** Selenium is used to extract:
  - Movie Name
  - Storyline (Plot Summary)
- **Storage:** Extracted data is saved in CSV format (`movies_2024.csv`) for further analysis.
- **Columns:** `Movie Name`, `Storyline`

### 2. Data Preprocessing and Analysis
- **Text Cleaning:** Stop words, punctuation, and unnecessary characters are removed using NLTK.
- **Vectorization:** TF-IDF Vectorizer converts storylines into numerical vectors.
- **Similarity Calculation:** Cosine similarity measures the closeness between storylines.

### 3. Recommendation System
- **Algorithm:** TF-IDF + Cosine Similarity
- **Input:** Users can enter a storyline or select a movie from the dataset.
- **Output:** Top 5 most similar movies with titles, storylines, and similarity scores.

### 4. Streamlit Interface
- **Interactive App:** Allows users to type a storyline or select a movie from a dropdown.
- **Visualization:** Displays top 5 recommended movies with their storylines.
- **Dynamic Interaction:** Users can explore different movie recommendations in real-time.

---

## Dataset
- **File:** `movies_cleaned_50.csv`  
- **Description:** Contains cleaned IMDb 2024 movie data.
- **Columns:**
  - `Movie Name`: The title of the movie
  - `Storyline`: The plot summary
  - `storyline_clean`: Preprocessed text used for similarity calculation

---

## Technical Stack
- **Language:** Python
- **Libraries/Tools:**
  - Web Scraping: Selenium
  - NLP: NLTK, Scikit-learn (TF-IDF, Count Vectorizer)
  - Recommendation Algorithms: Cosine Similarity
  - Web Framework: Streamlit
  - Data Manipulation: Pandas
- **Environment:** VS Code or Python environment

---

## Project Files
1. `scrape.py` – Scrapes IMDb 2024 movies and storylines using Selenium.
2. `preprocess_recommend.py` – Cleans and preprocesses storyline data, generates `movies_cleaned_50.csv`.
3. `run_recommendations.py` – Runs the recommendation system via command line for a storyline or movie name.
4. `app.py` – Streamlit app for an interactive user interface.
5. `data/movies_2024.csv` – Raw scraped data.
6. `data/movies_cleaned_50.csv` – Preprocessed data used for recommendations.

---

## How to Run

### 1. Command-Line Recommendation
```bash
python run_recommendations.py
```
- Enter a **movie name** or a **custom storyline**.
- System outputs **top 5 recommended movies**.

### 2. Streamlit App
```bash
streamlit run app.py
```
- Select a movie from the dropdown **or** type a storyline.
- Click **Get Recommendations**.
- See top 5 recommended movies dynamically.

---

## Example Use Case

**Input:**  
```
A young wizard begins his journey at a magical school where he makes friends and enemies, facing dark forces along the way.
```

**Output:**  
1. **The Wizard’s Journey** – A boy discovers his magical abilities and faces a powerful sorcerer.  
2. **The Magic Academy** – A young student navigates life at a school for magic, facing powerful challenges.  
3. **The Dark Sorcerer** – A young hero confronts an ancient sorcerer threatening the magical world.  
4. …  

---

## Project Highlights
- Handles **both movie names and custom storylines** as input.
- Fully **interactive Streamlit interface** for live recommendations.
- Uses **TF-IDF + Cosine Similarity** for accurate content-based recommendations.
- Dataset and scripts are **well-structured** for scalability and reuse.

---

## License
This project is released under the MIT License.

