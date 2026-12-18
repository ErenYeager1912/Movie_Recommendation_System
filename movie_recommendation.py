# Movie Recommendation System
# Simple Python project for beginners

import csv

# Read movie details from the CSV file
movies = []

with open("movies.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        movies.append(row)

print("===== MOVIE RECOMMENDATION SYSTEM =====")
print("Available genres: Action, Comedy, Romance, Thriller, Animation")

# Get the user's favourite genre
genre = input("\nEnter your favourite movie genre: ").strip().lower()

# Find movies that match the selected genre
recommended = []

for movie in movies:
    if genre in movie["genre"].lower():
        recommended.append(movie)

# Display the recommendations
if len(recommended) > 0:
    print("\nMovies recommended for you:")
    for movie in recommended:
        print("-", movie["title"], "(" + movie["year"] + ")")
        print("  Rating:", movie["rating"])
        print("  Description:", movie["description"])
else:
    print("\nSorry, no movies found for that genre.")

print("\nThank you for using the Movie Recommendation System!")
