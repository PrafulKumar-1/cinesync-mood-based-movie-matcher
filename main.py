import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Synthetic movie data with mood scores
data = {
    'Movie': ['Movie A', 'Movie B', 'Movie C', 'Movie D', 'Movie E'],
    'Action': [0.8, 0.2, 0.1, 0.6, 0.3],
    'Comedy': [0.1, 0.7, 0.2, 0.2, 0.6],
    'Drama': [0.2, 0.3, 0.9, 0.4, 0.5],
    'Romance': [0.1, 0.6, 0.3, 0.7, 0.8],
    'Thriller': [0.7, 0.1, 0.5, 0.8, 0.2]
}

df = pd.DataFrame(data)
df = df.set_index('Movie')

def recommend_movies(user_mood, df, top_n=3):
    """
    Recommends movies based on user-defined emotional states.

    Args:
        user_mood (dict): A dictionary representing the user's mood,
                           with keys as genres and values as mood scores.
        df (pd.DataFrame): DataFrame containing movie data.
        top_n (int): Number of movies to recommend.

    Returns:
        list: A list of recommended movie titles.
    """

    user_profile = pd.Series(user_mood)
    similarities = cosine_similarity(df, user_profile.values.reshape(1, -1))
    similarities = pd.Series(similarities.flatten(), index=df.index)
    recommendations = similarities.sort_values(ascending=False).head(top_n)
    return recommendations.index.tolist()

# Example usage:
user_mood = {
    'Action': 0.2,
    'Comedy': 0.8,
    'Drama': 0.1,
    'Romance': 0.7,
    'Thriller': 0.1
}

recommendations = recommend_movies(user_mood, df)
print("Recommended Movies:", recommendations)