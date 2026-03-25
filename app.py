import streamlit as st
import pickle
import pandas as pd

# -------------------------------
# LOAD DATA
# -------------------------------
movies_dict = pickle.load(open('movie_list.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------------------------------
# RECOMMEND FUNCTION
# -------------------------------
def recommend(movie):
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]

        movie_list = sorted(
            list(enumerate(distances)),
            reverse=True,
            key=lambda x: x[1]
        )[1:6]

        recommended_movies = []

        for i in movie_list:
            recommended_movies.append(movies.iloc[i[0]].title)

        return recommended_movies

    except Exception as e:
        return []

# -------------------------------
# STREAMLIT UI
# -------------------------------
st.set_page_config(page_title="Movie Recommender", layout="centered")

st.title("🎬 Movie Recommendation System")
st.write("Select a movie and get similar recommendations")

# Dropdown
selected_movie_name = st.selectbox(
    "Choose a movie",
    movies['title'].values
)

# Button (unique key added)
if st.button("Recommend", key="recommend_btn"):

    recommendations = recommend(selected_movie_name)

    if recommendations:
        st.subheader("Top 5 Recommended Movies 🎥")

        for i, movie in enumerate(recommendations, 1):
            st.write(f"{i}. {movie}")

    else:
        st.error("Something went wrong. Please check your data files.")