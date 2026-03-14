# Bu kod, data/raw/imdb_top_1000.csv dosyasını oluşturur.
import pandas as pd
import numpy as np
import random

def generate_imdb_data():
    genres_list = ['Drama', 'Crime', 'Action', 'Adventure', 'Biography', 'History', 'Sci-Fi', 'Romance', 'Western', 'Fantasy', 'Horror', 'Thriller', 'Animation']
    directors = ['Christopher Nolan', 'Steven Spielberg', 'Martin Scorsese', 'Quentin Tarantino', 'Greta Gerwig', 'Bong Joon Ho', 'Hayao Miyazaki']
    
    data = []
    for i in range(1, 1001):
        # Rastgele tür seçimi (Çoklu tür simülasyonu)
        movie_genres = random.sample(genres_list, k=random.randint(1, 3))
        
        row = {
            'movie_id': i,
            'imdb_id': f'tt{1000000+i}',
            'title': f'Movie Title {i}',
            'release_year': random.randint(1970, 2023),
            'duration_minutes': random.randint(90, 180),
            'genres': ", ".join(movie_genres),
            'imdb_rating': round(random.uniform(7.0, 9.9), 1),
            'director': random.choice(directors),
            'votes': random.randint(10000, 2000000)
        }
        data.append(row)

    df = pd.DataFrame(data)
    # Dosyayı kaydet
    df.to_csv('movie_sentiment_pipeline/data/raw/imdb_top_1000.csv', index=False)
    print("✅ data/raw/imdb_top_1000.csv başarıyla oluşturuldu.")

# Fonksiyonu çalıştır
generate_imdb_data()