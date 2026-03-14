# scripts/04_sentiment_analysis.R

suppressPackageStartupMessages({
  library(tidyverse)
  library(tidytext)
  library(sentimentr)
  library(DBI)
  library(RSQLite)
})

cat("=== R Sentiment Analysis Started ===\n")


if (file.exists("data/movie_analysis.db")) {
  db_path <- "data/movie_analysis.db"
} else if (file.exists("../data/movie_analysis.db")) {
  db_path <- "../data/movie_analysis.db"
} else {
  # If the database cannot be found, print the current directory and stop.
  cat(paste("Current Working Directory:", getwd(), "\n"))
  stop("ERROR: 'movie_analysis.db' not found in the 'data' folder! Please check the file structure.")
}

cat(paste("Target Database Path:", db_path, "\n"))

conn <- dbConnect(SQLite(), db_path)
cat(paste("✅ Successfully connected to database.\n"))

query <- "
  SELECT r.review_id, r.movie_id, r.review_text, m.genres
  FROM reviews r
  JOIN movies m ON r.movie_id = m.movie_id
  WHERE r.review_text IS NOT NULL AND r.review_text != ''
"
reviews_df <- dbGetQuery(conn, query)
cat(paste("✅ Number of reviews to analyze:", nrow(reviews_df), "\n"))

cat("[1/3] Performing sentence-level sentiment analysis (sentimentr)...\n")
sentiment_scores <- reviews_df %>%
  get_sentences() %>%
  sentiment_by(by = c('review_id', 'movie_id'))

reviews_analyzed <- reviews_df %>%
  inner_join(sentiment_scores, by = c("review_id", "movie_id")) %>%
  select(review_id, movie_id, genres, review_text, ave_sentiment)

cat("[2/3] Calculating aggregation statistics...\n")

movie_sentiment_summary <- reviews_analyzed %>%
  group_by(movie_id) %>%
  summarise(
    genre = trimws(str_split(genres, ",")[[1]][1]), 
    compound_score = mean(ave_sentiment, na.rm = TRUE),
    total_reviews = n(),
    positive_count = sum(ave_sentiment > 0.05),
    negative_count = sum(ave_sentiment < -0.05),
    neutral_count = sum(ave_sentiment >= -0.05 & ave_sentiment <= 0.05)
  )

genre_performance <- reviews_analyzed %>%
  mutate(genre_list = str_split(genres, ", ")) %>%
  unnest(genre_list) %>%
  group_by(genre_list) %>%
  summarise(
    avg_sentiment_score = mean(ave_sentiment, na.rm = TRUE),
    total_movies = n_distinct(movie_id),
    total_reviews = n(),
    positivity_ratio = sum(ave_sentiment > 0) / n()
  ) %>%
  rename(genre = genre_list) %>%
  mutate(avg_imdb_rating = 0) # Placeholder, will be updated in Python

cat("[3/3] Writing results to database...\n")
dbWriteTable(conn, "sentiment_results", movie_sentiment_summary, overwrite = TRUE)
dbWriteTable(conn, "genre_performance", genre_performance, overwrite = TRUE)

dbDisconnect(conn)
cat("=== Analysis Completed Successfully! ===\n")