
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Pydantic model for request/response
class Movie(BaseModel):
    id: int
    title: str
    watched: bool = False

# In-memory "database"
movies: List[Movie] = []

# Create a new movie
@app.post("/movies/", response_model=Movie)
def add_movie(movie: Movie):
    movies.append(movie)
    return movie

# Get all movies
@app.get("/movies/", response_model=List[Movie])
def get_movies():
    return movies

# Get a movie by ID
@app.get("/movies/{movie_id}", response_model=Movie)
def get_movie(movie_id: UUID):
    for movie in movies:
        if movie.id == movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")

# Update a movie (e.g. title or watched status)
@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: UUID, updated_data: Movie):
    for index, movie in enumerate(movies):
        if movie.id == movie_id:
            movies[index] = updated_data
            return updated_data
    raise HTTPException(status_code=404, detail="Movie not found")

# Delete a movie
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: UUID):
    for index, movie in enumerate(movies):
        if movie.id == movie_id:
            del movies[index]
            return {"detail": "Movie deleted"}
    raise HTTPException(status_code=404, detail="Movie not found")
