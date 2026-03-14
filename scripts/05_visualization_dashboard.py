# scripts/05_visualization_dashboard.py
import sys
import os
print("--- ENVIRONMENT CHECK ---")
print(f"Running Python Path: {sys.executable}")
try:
    import seaborn
    print(f"✅ Seaborn found! Path: {os.path.dirname(seaborn.__file__)}")
except ImportError as e:
    print(f"❌ Seaborn NOT INSTALLED! Error: {e}")
print("---------------------------")
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'data', 'movie_analysis.db')
REPORT_DIR = os.path.join(BASE_DIR, 'reports', 'visualizations')

os.makedirs(REPORT_DIR, exist_ok=True)

plt.style.use('ggplot') 
sns.set_theme(style="whitegrid")

class MovieDashboard:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        print(f"Connection established: {DB_PATH}")

    def fetch_data(self):
        """Fetches analysis results from database and completes missing data"""
        print("Fetching and merging data...")
        
        df_genre = pd.read_sql("SELECT * FROM genre_performance", self.conn)
        
        query_imdb = """
        SELECT 
            mg.genre_clean as genre,
            AVG(m.imdb_rating) as real_imdb_rating
        FROM movie_genres mg
        JOIN movies m ON mg.movie_id = m.movie_id
        GROUP BY mg.genre_clean
        """
        df_imdb = pd.read_sql(query_imdb, self.conn)
        
        self.full_data = pd.merge(df_genre, df_imdb, on='genre', how='left')
        
        self.full_data = self.full_data[self.full_data['total_movies'] >= 3]
        
        print(f"{len(self.full_data)} genres prepared for analysis.")
        return self.full_data

    def generate_dashboard(self):
        """Creates a dashboard containing all charts"""
        df = self.full_data.sort_values('avg_sentiment_score', ascending=False)
        
        fig, axes = plt.subplots(2, 2, figsize=(18, 12))
        fig.suptitle('IMDb Top 1000: Multi-Language Sentiment Analysis Report', fontsize=20, fontweight='bold')
        
        ax1 = axes[0, 0]
        sns.barplot(data=df.head(10), x='avg_sentiment_score', y='genre', palette='viridis', ax=ax1)
        ax1.set_title('Top 10 Genres by Sentiment Score', fontsize=14)
        ax1.set_xlabel('Average Sentiment Score')
        
        ax2 = axes[0, 1]
        sns.scatterplot(
            data=df, 
            x='real_imdb_rating', 
            y='avg_sentiment_score', 
            size='total_reviews', 
            hue='genre',
            sizes=(50, 400), 
            legend=False, 
            palette='deep',
            ax=ax2
        )
        sns.regplot(data=df, x='real_imdb_rating', y='avg_sentiment_score', scatter=False, ax=ax2, color='red', line_kws={'linestyle':'--'})
        ax2.set_title('Correlation between IMDb Rating and Review Sentiment', fontsize=14)
        ax2.set_xlabel('Average IMDb Rating')
        ax2.set_ylabel('Review Sentiment Score')
        
        ax3 = axes[1, 0]
        sns.regplot(data=df, x='total_reviews', y='positivity_ratio', ax=ax3, color='orange')
        ax3.set_title('Review Volume vs. Positivity Ratio', fontsize=14)
        ax3.set_xlabel('Total Review Count')
        ax3.set_ylabel('Positive Review Ratio (%)')

        print("Generating Word Cloud...")
        ax4 = axes[1, 1]
        
        text_query = """
        SELECT r.review_text 
        FROM reviews r
        JOIN movie_genres mg ON r.movie_id = mg.movie_id
        WHERE mg.genre_clean = 'Drama'
        LIMIT 500
        """
        reviews = pd.read_sql(text_query, self.conn)
        text = " ".join(review for review in reviews['review_text'] if review)
        
        if text:
            wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
            ax4.imshow(wordcloud, interpolation='bilinear')
            ax4.axis('off')
            ax4.set_title('Most Frequent Words in Drama Genre', fontsize=14)
        else:
            ax4.text(0.5, 0.5, "Insufficient Data", ha='center')

        plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Make space for title
        output_path = os.path.join(REPORT_DIR, 'dashboard_summary.png')
        plt.savefig(output_path, dpi=300)
        print(f"✅ Dashboard saved: {output_path}")
        plt.show()

    def close(self):
        self.conn.close()

if __name__ == "__main__":
    dashboard = MovieDashboard()
    try:
        dashboard.fetch_data()
        dashboard.generate_dashboard()
    except Exception as e:
        print(f"ERROR OCCURRED: {e}")
    finally:
        dashboard.close()