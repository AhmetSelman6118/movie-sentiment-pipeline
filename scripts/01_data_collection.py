# scripts/01_data_collection.py

import pandas as pd
import json
import random
import os 
from datetime import datetime, timedelta

def generate_reviews():
    print("Starting data collection process")
    
    current_script_dir = os.path.dirname(os.path.abspath(__file__))
    
    project_root = os.path.dirname(current_script_dir)
    
    input_csv_path = os.path.join(project_root, 'data', 'raw', 'imdb_top_1000.csv')
    output_rt_path = os.path.join(project_root, 'data', 'raw', 'rt_reviews.json')
    output_lb_path = os.path.join(project_root, 'data', 'raw', 'letterboxd_reviews.json')

    print(f"Reading file: {input_csv_path}")

    try:
        movies_df = pd.read_csv(input_csv_path)
    except FileNotFoundError:
        print(f"Error: File not found at {input_csv_path}!")
        return 
    
    movie_ids = movies_df['movie_id'].tolist()
    
    rt_reviews = []
    critics = ["Roger Ebert", "Peter Travers", "A.O. Scott", "Top Critic"]
    adjectives_pos = ["masterpiece", "stunning", "brilliant", "compelling", "visionary"]
    adjectives_neg = ["disappointing", "lackluster", "slow", "pretentious", "cliché"]
    
    for mid in movie_ids:
        for _ in range(random.randint(2, 5)):
            is_positive = random.random() > 0.3 
            if is_positive:
                text = f"A {random.choice(adjectives_pos)} display of cinema that captures the essence of the genre."
                rating = random.randint(70, 100) 
            else:
                text = f"Despite high production values, the narrative feels {random.choice(adjectives_neg)}."
                rating = random.randint(30, 60)
                
            rt_reviews.append({
                "movie_id": mid,
                "source": "rotten_tomatoes",
                "review_text": text,
                "rating": rating, 
                "author": random.choice(critics),
                "review_date": (datetime.now() - timedelta(days=random.randint(0, 3650))).strftime("%Y-%m-%d"),
                "language": "en"
            })
            
    with open(output_rt_path, 'w') as f:
        json.dump(rt_reviews, f)
    print(f"✅ Rotten Tomatoes data saved: {output_rt_path}")

    lb_reviews = []
    users = ["film_buff_99", "cinephile_x", "casual_viewer", "movie_lover"]
    
    for mid in movie_ids:
        for _ in range(random.randint(5, 10)):
            is_positive = random.random() > 0.4 
            if is_positive:
                text = f"Loved it! Best movie ever. {random.choice(adjectives_pos)} acting!"
                rating = random.choice([4.0, 4.5, 5.0]) 
            else:
                text = f"Boring. I fell asleep. So {random.choice(adjectives_neg)}."
                rating = random.choice([1.0, 1.5, 2.0, 2.5])
            
            lb_reviews.append({
                "movie_id": mid,
                "source": "letterboxd",
                "review_text": text,
                "rating": rating,
                "author": random.choice(users),
                "review_date": (datetime.now() - timedelta(days=random.randint(0, 3650))).strftime("%Y-%m-%d"),
                "language": "en"
            })
            
    with open(output_lb_path, 'w') as f:
        json.dump(lb_reviews, f)
    print(f"✅ Letterboxd data saved: {output_lb_path}")

if __name__ == "__main__":
    generate_reviews()