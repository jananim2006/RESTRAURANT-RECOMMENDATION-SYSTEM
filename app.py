import difflib

import pandas as pd
import streamlit as st

DATA_PATH = "D:\\restraurant recommendation system\\dataset.csv"  # change if your file is somewhere else

st.set_page_config(page_title="Restaurant Recommender", page_icon="🍽️")


@st.cache_data
def load_data():
    try:
        df = pd.read_csv(DATA_PATH)
    except UnicodeDecodeError:
        df = pd.read_csv(DATA_PATH, encoding="latin-1")

    df = df.dropna(subset=["Restaurant Name"]).drop_duplicates()
    df["Cuisines"] = df["Cuisines"].fillna("Unknown")
    df["City"] = df["City"].fillna("Unknown")
    df["Aggregate rating"] = pd.to_numeric(
        df["Aggregate rating"], errors="coerce"
    ).fillna(0)
    return df.reset_index(drop=True)


def recommend(df, cuisine, city, top_n):
    matches = df[df["Cuisines"].str.contains(cuisine, case=False, regex=False)]
    if city != "All cities":
        matches = matches[matches["City"] == city]
    # Best rating first; more votes breaks a tie
    return matches.sort_values(
        ["Aggregate rating", "Votes"], ascending=False
    ).head(top_n)


df = load_data()

# All individual cuisine names, e.g. "North Indian", "Chinese"
all_cuisines = sorted(
    {c.strip() for row in df["Cuisines"] for c in row.split(",")}
)

st.title("🍽️ Restaurant Recommender")

cuisine = st.text_input(
    "Which cuisine do you want?", placeholder="e.g. Chinese"
).strip()
city = st.selectbox("City", ["All cities"] + sorted(df["City"].unique()))
top_n = st.slider("Number of results", 3, 20, 5)

if cuisine:
    results = recommend(df, cuisine, city, top_n)

    if results.empty:
        st.warning(f"No restaurants found for '{cuisine}' in {city}.")
        lookup = {c.lower(): c for c in all_cuisines}
        close = difflib.get_close_matches(cuisine.lower(), lookup, n=3)
        if close:
            st.info("Did you mean: " + ", ".join(lookup[c] for c in close))
    else:
        best = results.iloc[0]
        st.success(
            f"Top pick: {best['Restaurant Name']} in {best['City']} "
            f"(rating {best['Aggregate rating']})"
        )
        st.dataframe(
            results[
                [
                    "Restaurant Name",
                    "City",
                    "Cuisines",
                    "Aggregate rating",
                    "Average Cost for two",
                    "Votes",
                ]
            ],
            hide_index=True,
        )