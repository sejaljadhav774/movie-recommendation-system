"""
Movie Recommendation System
- Uses Content-Based Filtering
- Recommends Top 5 movies based on liked movie's genre
- Tech: Python, Streamlit Logic (Console Version)
"""

# Dataset of Movies - Title + Genre + Rating
movies = [
    {"title": "3 Idiots", "genre": "Comedy Drama", "rating": 8.4},
    {"title": "Dangal", "genre": "Drama Sport", "rating": 8.3},
    {"title": "Chhichhore", "genre": "Comedy Drama", "rating": 8.3},
    {"title": "War", "genre": "Action Thriller", "rating": 6.5},
    {"title": "Pathaan", "genre": "Action Thriller", "rating": 5.9},
    {"title": "Don", "genre": "Action Thriller", "rating": 7.1},
    {"title": "Jawan", "genre": "Action Drama", "rating": 7.0},
    {"title": "KGF", "genre": "Action Drama", "rating": 8.2},
    {"title": "Pushpa", "genre": "Action Drama", "rating": 7.6},
    {"title": "Yeh Jawaani Hai Deewani", "genre": "Comedy Romance", "rating": 7.1},
    {"title": "Chennai Express", "genre": "Comedy Action", "rating": 6.0},
    {"title": "Stree", "genre": "Comedy Horror", "rating": 7.5},
    {"title": "Bhool Bhulaiyaa", "genre": "Comedy Horror", "rating": 7.2},
    {"title": "Kabir Singh", "genre": "Romance Drama", "rating": 7.0},
    {"title": "Aashiqui 2", "genre": "Romance Drama", "rating": 7.0},
    {"title": "Dil Bechara", "genre": "Romance Drama", "rating": 8.3},
    {"title": "Andhadhun", "genre": "Thriller Crime", "rating": 8.2},
    {"title": "Drishyam", "genre": "Thriller Crime", "rating": 8.2},
    {"title": "Gully Boy", "genre": "Drama Music", "rating": 7.4},
    {"title": "Animal", "genre": "Action Drama", "rating": 6.1},
]

def find_movie(title):
    """Find movie by title (case-insensitive)"""
    for movie in movies:
        if movie["title"].lower() == title.lower():
            return movie
    return None

def recommend_movies(liked_movie):
    """
    Content-Based Filtering:
    1. Get genre of liked movie
    2. Find other movies with same genre
    3. Sort by rating (highest first)
    4. Return Top 5
    """
    recommendations = []
    for movie in movies:
        if movie["title"] != liked_movie["title"] and movie["genre"] == liked_movie["genre"]:
            recommendations.append(movie)

    # Sort by rating - Best movie first
    recommendations.sort(key=lambda x: x["rating"], reverse=True)
    return recommendations[:5]

# Main Program
print("=" * 45)
print("   MOVIE RECOMMENDATION SYSTEM")
print("=" * 45)
print("\nAvailable Movies:")
for movie in movies:
    print(f" - {movie['title']} ({movie['genre']})")

user_input = input("\nEnter a movie you liked: ")
liked = find_movie(user_input)

if liked is None:
    print("\nMovie not found! Please check spelling.")
else:
    print(f"\nYou liked: {liked['title']} | Genre: {liked['genre']} | Rating: {liked['rating']}")
    print("\nTop 5 Recommendations For You:")
    print("-" * 35)
    results = recommend_movies(liked)
    if len(results) == 0:
        print("No similar movies found.")
    else:
        for i, movie in enumerate(results, 1):
            print(f"{i}. {movie['title']} - {movie['genre']} - Rating: {movie['rating']}")