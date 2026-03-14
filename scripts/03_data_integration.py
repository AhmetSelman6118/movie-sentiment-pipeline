# scripts/03_data_integration.py
import pandas as pd
import sqlite3
import json
import os
import re
from abc import ABC, abstractmethod

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, 'data', 'movie_analysis.db')

class DataSource(ABC):
    @abstractmethod
    def load_data(self) -> pd.DataFrame: pass
    @abstractmethod
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame: pass

class IMDbSource(DataSource):
    def __init__(self):
        self.filepath = os.path.join(PROJECT_ROOT, 'data', 'raw', 'imdb_top_1000.csv')
    
    def load_data(self) -> pd.DataFrame:
        print(f"Loading IMDb data from: {self.filepath}")
        return pd.read_csv(self.filepath)
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        df['genres'] = df['genres'].fillna('Unknown')
        df['director'] = df['director'].fillna('Unknown')
        df['imdb_rating'] = pd.to_numeric(df['imdb_rating'], errors='coerce')
        df['title'] = df['title'].str.strip()
        return df

class ReviewSource(DataSource):
    def __init__(self, source_name: str):
        self.source_name = source_name
        filename = 'rt_reviews.json' if source_name == 'rotten_tomatoes' else 'letterboxd_reviews.json'
        self.filepath = os.path.join(PROJECT_ROOT, 'data', 'raw', filename)
    
    def load_data(self) -> pd.DataFrame:
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return pd.DataFrame(data)
        except FileNotFoundError:
            return pd.DataFrame()
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        if df.empty: return df
        df['review_text'] = df['review_text'].apply(self._clean_text)
        df['rating'] = df['rating'].apply(self._normalize_rating)
        return df
    
    def _clean_text(self, text: str) -> str:
        if not isinstance(text, str): return ""
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text.lower() 
    
    def _normalize_rating(self, rating):
        if self.source_name == 'rotten_tomatoes': return float(rating) / 10.0
        elif self.source_name == 'letterboxd': return float(rating) * 2.0
        return float(rating)

class GenreProcessor:
    def __init__(self, conn): self.conn = conn
    def normalize_genres(self, movies_df):
        movies_df['genre_list'] = movies_df['genres'].str.split(', ')
        exploded = movies_df.explode('genre_list')
        genre_table = exploded[['movie_id', 'genre_list']].rename(columns={'genre_list': 'genre_clean'})
        genre_table['genre_clean'] = genre_table['genre_clean'].str.strip()
        genre_table.to_sql('movie_genres', self.conn, if_exists='replace', index=False)

class DataIntegrator:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.genre_processor = GenreProcessor(self.conn)
    
    def integrate_all_sources(self):
        print("=== Data Integration Started (Corrected) ===")
        
        imdb_source = IMDbSource()
        movies_df = imdb_source.clean_data(imdb_source.load_data())
        movies_df.to_sql('movies', self.conn, if_exists='replace', index=False)
        
        self.genre_processor.normalize_genres(movies_df)
        
        all_reviews = []
        for source in ['rotten_tomatoes', 'letterboxd']:
            review_source = ReviewSource(source)
            reviews_df = review_source.clean_data(review_source.load_data())
            all_reviews.append(reviews_df)
        
        combined_reviews = pd.concat(all_reviews, ignore_index=True)
        
        combined_reviews['review_id'] = combined_reviews.index + 1
        
        combined_reviews.to_sql('reviews', self.conn, if_exists='replace', index=False)
        print(f"✅ {len(combined_reviews)} reviews saved with 'review_id' generated.")
        
    def __del__(self):
        if self.conn: self.conn.close()

if __name__ == "__main__":
    integrator = DataIntegrator()
    integrator.integrate_all_sources()