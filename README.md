# Movie Recommendation System

## About
This beginner-friendly Python project recommends movies based on the user's favourite genre.

## Features
- Reads movie details from `movies.csv`.
- Asks the user to enter a genre.
- Displays matching movies with their year, rating and description.
- Shows a message when no matching movie is found.

## Requirements
- Python 3
- No extra Python libraries are required.

## How to run
1. Keep `movie_recommendation.py` and `movies.csv` in the same folder.
2. Open a terminal in this folder.
3. Run:

```bash
python movie_recommendation.py
```

## Example
```text
===== MOVIE RECOMMENDATION SYSTEM =====
Available genres: Action, Comedy, Romance, Thriller, Animation

Enter your favourite movie genre: action

Movies recommended for you:
- The Dark Knight (2008)
  Rating: 9.0
  Description: A hero protects a city from crime
...
```

## Note
This is a simple content-based recommendation project. It matches the genre entered by the user with the genre stored in the dataset.
