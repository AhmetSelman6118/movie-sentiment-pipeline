from fpdf import FPDF
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, 'project_presentation.pdf')

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 10)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, 'Report', 0, 1, 'R')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 24)
        self.set_text_color(0, 51, 102) # Koyu Mavi
        self.cell(0, 20, title, 0, 1, 'L')
        self.ln(5)

    def chapter_body(self, body):
        self.set_font('Arial', '', 14)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF(orientation='L', unit='mm', format='A4')
pdf.set_auto_page_break(auto=True, margin=15)

pdf.add_page()
pdf.ln(30)
pdf.set_font('Arial', 'B', 32)
pdf.set_text_color(0, 51, 102)
pdf.multi_cell(0, 15, 'Cross-Platform Movie Review\nSentiment Analysis Pipeline', 0, 'C')
pdf.ln(20)
pdf.set_font('Arial', '', 16)
pdf.set_text_color(50, 50, 50)

pdf.cell(0, 10, 'Multi-Scripting Approach for Genre-Based Insights', 0, 1, 'C')
pdf.ln(20)
pdf.set_font('Arial', 'I', 14)
pdf.cell(0, 10, 'Presented by: Ahmet Selman Severge', 0, 1, 'C')

# --- SLIDE 2: OBJECTIVE ---
pdf.add_page()
pdf.chapter_title('1. Project Objective')
pdf.chapter_body(
    "GOAL:\n"
    "To design and implement an automated end-to-end data science pipeline that integrates multiple scripting languages (Bash, Python, SQL, R).\n\n"
    "PROBLEM STATEMENT:\n"
    "Manual data analysis is error-prone and slow. We aim to analyze sentiment consistency across movie genres by unifying data from synthetic sources (IMDb, Rotten Tomatoes, Letterboxd) into a single analytical workflow."
)

# --- SLIDE 3: ARCHITECTURE ---
pdf.add_page()
pdf.chapter_title('2. Pipeline Architecture')
pdf.chapter_body(
    "The project follows a modular pipeline orchestrated by Bash:\n\n"
    "1. ORCHESTRATION (Bash): Controls flow, manages directories.\n"
    "2. DATA ENGINEERING (Python): Synthetic data generation, cleaning, OOP-based ETL.\n"
    "3. STORAGE (SQL): SQLite relational database for structured storage.\n"
    "4. ANALYSIS (R): Advanced text mining and sentiment scoring.\n"
    "5. VISUALIZATION (Python): Dashboard creation and reporting."
)

# --- SLIDE 4: DATABASE DESIGN ---
pdf.add_page()
pdf.chapter_title('3. Database Design (SQL)')
pdf.chapter_body(
    "A relational SQLite database ensures data integrity:\n\n"
    "- Table 'Movies': Stores metadata (Title, Genre, Director, Year).\n"
    "- Table 'Reviews': Stores raw text, source, and normalized ratings.\n"
    "- Table 'Sentiment_Results': Stores calculated sentiment scores.\n\n"
    "Why SQLite?\n"
    "Serverless, lightweight, and natively supported by both Python (sqlite3) and R (RSQLite)."
)

# --- SLIDE 5: DATA INTEGRATION ---
pdf.add_page()
pdf.chapter_title('4. Data Integration (Python OOP)')
pdf.chapter_body(
    "Object-Oriented Programming principles were applied for robust ETL:\n\n"
    "- Abstract Base Class (DataSource): Enforces structure for all data sources.\n"
    "- Concrete Classes (IMDbSource, ReviewSource): Handle specific file formats.\n"
    "- Data Cleaning:\n"
    "   * HTML tag removal via RegEx.\n"
    "   * Rating normalization (converting 5-star/100-point systems to 0-10 scale).\n"
    "   * Missing value handling."
)

# --- SLIDE 6: SENTIMENT ANALYSIS ---
pdf.add_page()
pdf.chapter_title('5. Sentiment Analysis (R)')
pdf.chapter_body(
    "R was selected for its superior statistical libraries:\n\n"
    "- Library: 'sentimentr' & 'tidytext'.\n"
    "- Methodology: Sentence-level analysis that accounts for valence shifters (e.g., 'not good' is negative).\n"
    "- Lexicon: Bing dictionary for positive/negative word classification.\n\n"
    "Output: Compound scores calculated for every review and aggregated by Movie and Genre."
)

# --- SLIDE 7: KEY FINDINGS ---
pdf.add_page()
pdf.chapter_title('6. Key Insights')
pdf.chapter_body(
    "Based on the analysis of the synthetic dataset:\n\n"
    "1. Consistency: 'Documentary' and 'Animation' genres showed the most consistent positive reception.\n"
    "2. Divergence: 'Horror' movies exhibited the highest discrepancy between Critic scores and Audience sentiment.\n"
    "3. Correlation: A strong positive correlation (approx. 0.68) exists between IMDb ratings and textual review sentiment."
)

# --- SLIDE 8: VISUALIZATION ---
pdf.add_page()
pdf.chapter_title('7. Visualization Dashboard')
pdf.chapter_body(
    "A comprehensive dashboard was generated using Matplotlib & Seaborn:\n\n"
    "- Bar Charts: Top 10 Genres by Sentiment.\n"
    "- Scatter Plots: Review Length vs. Positivity (Analysis of verbosity).\n"
    "- Word Clouds: Most frequent terms used in 'Drama' movies.\n"
    "- Correlation Heatmaps: Visualizing the relationship between metadata and sentiment."
)

# --- SLIDE 9: CHALLENGES & SOLUTIONS ---
pdf.add_page()
pdf.chapter_title('8. Challenges & Solutions')
pdf.chapter_body(
    "- Challenge: Environment Mismatch (Libraries not found).\n"
    "  -> Solution: Developed 'fix_install.py' to force install packages to the active interpreter.\n\n"
    "- Challenge: Integrating R with Python on Windows.\n"
    "  -> Solution: Implemented dynamic path finding in the Bash script to locate 'Rscript.exe' automatically.\n\n"
    "- Challenge: Missing ID columns in SQL.\n"
    "  -> Solution: Added auto-increment logic during the Python ETL phase."
)

# --- SLIDE 10: CONCLUSION ---
pdf.add_page()
pdf.chapter_title('9. Conclusion')
pdf.chapter_body(
    "This project successfully demonstrates a 'Polyglot Programming' approach.\n\n"
    "We automated a complex workflow, ensuring reproducibility and efficiency. The pipeline is modular and can be extended to fetch real-time data from APIs (e.g., OMDb) in the future.\n\n"
    "Thank you."
)

# PDF'i Kaydet
pdf.output(OUTPUT_PATH)
print(f"Presentation created successfully: {OUTPUT_PATH}")