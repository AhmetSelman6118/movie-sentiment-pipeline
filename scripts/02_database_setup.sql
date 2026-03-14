-- scripts/02_database_setup.sql

DROP TABLE IF EXISTS sentiment_results;
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS movies;
DROP TABLE IF EXISTS genre_performance;
DROP TABLE IF EXISTS movie_genres;

CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY,
    imdb_id VARCHAR(20),
    title TEXT NOT NULL,
    release_year INTEGER,
    duration_minutes INTEGER,
    genres TEXT,
    imdb_rating DECIMAL(3,1),
    director TEXT,
    votes INTEGER
);

CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    source VARCHAR(50),  -- 'rotten_tomatoes', 'letterboxd'
    review_text TEXT,
    rating DECIMAL(3,1), 
    author VARCHAR(100),
    review_date DATE,
    language VARCHAR(10),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);

CREATE TABLE sentiment_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    genre VARCHAR(50),
    positive_count INTEGER DEFAULT 0,
    negative_count INTEGER DEFAULT 0,
    neutral_count INTEGER DEFAULT 0,
    compound_score DECIMAL(4,3),
    total_reviews INTEGER,
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);

CREATE TABLE genre_performance (
    genre VARCHAR(50) PRIMARY KEY,
    avg_sentiment_score DECIMAL(4,3),
    avg_imdb_rating DECIMAL(3,1),
    total_movies INTEGER,
    positivity_ratio DECIMAL(4,3)
);

CREATE TABLE movie_genres (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    genre_clean VARCHAR(50),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);