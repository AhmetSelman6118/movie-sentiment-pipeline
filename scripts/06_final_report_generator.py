import sqlite3
import pandas as pd
import os
import numpy as np
from textblob import TextBlob

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'data', 'movie_analysis.db')
REPORT_PATH = os.path.join(BASE_DIR, 'reports', 'FINAL_REPORT.md')

def generate_report():
    conn = sqlite3.connect(DB_PATH)
    print("=== GENERATING FINAL RESEARCH REPORT ===")
    
    report_content = ["# Final Project Report: IMDb Sentiment Analysis\n"]
    
    query = """
    SELECT 
        m.movie_id, m.title, m.release_year, m.director, m.imdb_rating,
        r.source, r.review_text, r.rating as user_rating,
        mg.genre_clean as genre
    FROM reviews r
    JOIN movies m ON r.movie_id = m.movie_id
    JOIN movie_genres mg ON m.movie_id = mg.movie_id
    WHERE r.review_text IS NOT NULL
    """
    df = pd.read_sql(query, conn)
    
    df['sentiment'] = df['review_text'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
    df['review_length'] = df['review_text'].apply(lambda x: len(str(x)))
    
    q1 = df.groupby('genre')['sentiment'].agg(['mean', 'std', 'count'])
    q1 = q1[q1['count'] > 10].sort_values('mean', ascending=False)
    
    report_content.append("## 1. Most Consistently Positive Genres")
    report_content.append("| Genre | Average Sentiment | Consistency (Low Std) |")
    report_content.append("|---|---|---|")
    for genre, row in q1.head(3).iterrows():
        report_content.append(f"| {genre} | {row['mean']:.3f} | {row['std']:.3f} |")
    report_content.append("\n**Comment:** The genres above are the most consistently liked by the audience.\n")

    movie_stats = df.groupby('movie_id').agg({
        'imdb_rating': 'first',
        'sentiment': 'mean'
    })
    correlation = movie_stats['imdb_rating'].corr(movie_stats['sentiment'])
    
    report_content.append("## 2. Correlation between IMDb Rating and Sentiment")
    report_content.append(f"- **Correlation Coefficient:** {correlation:.3f}")
    if correlation > 0.5:
        desc = "Strong positive correlation (Higher rated movies have more positive reviews)."
    elif correlation > 0.1:
        desc = "Weak positive correlation."
    else:
        desc = "No correlation or negative correlation."
    report_content.append(f"- **Result:** {desc}\n")

    q3 = df.groupby('source')['sentiment'].mean()
    
    report_content.append("## 3. Professional Critics vs. Casual Viewers")
    rt_score = q3.get('rotten_tomatoes', 0)
    lb_score = q3.get('letterboxd', 0)
    report_content.append(f"- **Rotten Tomatoes (Critics) Avg. Sentiment:** {rt_score:.3f}")
    report_content.append(f"- **Letterboxd (Viewers) Avg. Sentiment:** {lb_score:.3f}")
    diff = rt_score - lb_score
    report_content.append(f"- **Difference:** {abs(diff):.3f} ({'Critics are more positive' if diff > 0 else 'Viewers are more positive'})\n")

    q4 = df.groupby(['genre', 'source'])['sentiment'].mean().unstack()
    q4['diff'] = abs(q4['rotten_tomatoes'] - q4['letterboxd'])
    top_discrepancy = q4.sort_values('diff', ascending=False).head(3)
    
    report_content.append("## 4. Genres with Highest Discrepancy between Critics and Audience")
    for genre, row in top_discrepancy.iterrows():
        report_content.append(f"- **{genre}:** Difference {row['diff']:.3f}")
    report_content.append("\n")

    q5 = df.groupby('director')['sentiment'].mean().sort_values(ascending=False)
    director_counts = df['director'].value_counts()
    valid_directors = director_counts[director_counts > 2].index
    q5 = q5[q5.index.isin(valid_directors)].head(5)
    
    report_content.append("## 5. Most Appreciated Directors (Sentiment Based)")
    for director, score in q5.items():
        report_content.append(f"- **{director}:** {score:.3f}")
    report_content.append("\n")

    df['decade'] = (df['release_year'] // 10) * 10
    q6 = df.groupby(['decade', 'genre'])['sentiment'].mean().reset_index()
    recent_trend = q6[q6['decade'] >= 2000].sort_values('sentiment', ascending=False).head(1)
    
    report_content.append("## 6. Evolution of Genre Reception Over Decades")
    if not recent_trend.empty:
        row = recent_trend.iloc[0]
        report_content.append(f"- Peak genre after the 2000s: **{row['genre']}** (Score: {row['sentiment']:.3f})")
    else:
        report_content.append("- Insufficient historical data found.")
    report_content.append("\n")

    corr_len = df['review_length'].corr(df['sentiment'])
    
    report_content.append("## 7. Relationship between Review Length and Sentiment")
    report_content.append(f"- **Correlation:** {corr_len:.3f}")
    if abs(corr_len) < 0.1:
        ans = "No significant correlation between review length and positivity."
    elif corr_len > 0:
        ans = "Longer reviews tend to be more positive."
    else:
        ans = "Longer reviews tend to be more critical/negative."
    report_content.append(f"- **Result:** {ans}\n")

    with open(REPORT_PATH, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_content))
    
    print("\n".join(report_content))
    print(f"\n✅ Report successfully saved to: {REPORT_PATH}")
    conn.close()

if __name__ == "__main__":
    generate_report()