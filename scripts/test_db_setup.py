# scripts/test_db_setup.py
import sqlite3
import os

def test_database_creation():
    print("Starting database setup test...")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    
    sql_file_path = os.path.join(project_root, 'scripts', '02_database_setup.sql')
    db_file_path = os.path.join(project_root, 'data', 'movie_analysis.db')

    try:
        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_script = f.read()
        print(f"SQL file read successfully: {sql_file_path}")
    except FileNotFoundError:
        print(f"ERROR: SQL file not found! Path: {sql_file_path}")
        return

    try:
        conn = sqlite3.connect(db_file_path)
        cursor = conn.cursor()
        print(f"Database connection successful: {db_file_path}")
        
        cursor.executescript(sql_script)
        conn.commit()
        print("SQL commands executed.")
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        table_names = [t[0] for t in tables]
        
        expected_tables = ['movies', 'reviews', 'sentiment_results', 'genre_performance', 'movie_genres']
        
        missing_tables = [t for t in expected_tables if t not in table_names]
        
        if not missing_tables:
            print("\nSUCCESS! All required tables exist in the database:")
            print(table_names)
        else:
            print(f"\nMISSING TABLES: {missing_tables}")

    except sqlite3.Error as e:
        print(f"\nSQL ERROR: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    test_database_creation()