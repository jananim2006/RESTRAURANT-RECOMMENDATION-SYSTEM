# RESTRAURANT-RECOMMENDATION-SYSTEM
# 🍽️ Restaurant Recommender

A Streamlit web app that recommends top-rated restaurants for the cuisine you type.

## Features

- Search by cuisine name (case-insensitive, partial matches work)
- Filter by city
- Choose how many results to see (3 to 20)
- Results ranked by rating, then by number of votes
- "Did you mean" suggestions when a search finds nothing

## Tech Stack

- Python
- Pandas
- Streamlit

## Project Structure

```
├── app.py          # Streamlit application
├── dataset.csv     # Restaurant data
└── README.md
```

## Dataset

The app expects a CSV file with these columns:

`Restaurant Name`, `City`, `Cuisines`, `Average Cost for two`, `Aggregate rating`, `Votes`

## Getting Started

1. Clone the repository

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Install the dependencies

   ```bash
   pip install streamlit pandas
   ```

3. In `app.py`, set the dataset path

   ```python
   DATA_PATH = "dataset.csv"
   ```

4. Run the app

   ```bash
   streamlit run app.py
   ```

## How It Works

1. The data is loaded and cleaned (duplicates and missing values are handled).
2. Restaurants whose cuisines contain your search text are selected.
3. They are filtered by city, sorted by rating and votes, and displayed.

## Future Improvements

- Filter by price range and minimum rating
- Recommend similar restaurants using TF-IDF and cosine similarity

## Author

**Janani**
