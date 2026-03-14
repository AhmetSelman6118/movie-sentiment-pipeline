# Cross-Platform Movie Review Sentiment Analysis Pipeline

> **Note:** Since synthetic data was used for this project simulation, the correlation metrics and sentiment trends may not reflect real-world movie patterns. The pipeline validates the technical implementation rather than cinematographic insights.

 The installer will automatically set up:

✅ Python 3.11

✅ R Language

✅ Git Bash

✅ All required libraries (Pandas, Scikit-learn, Tidyverse, etc.)
**Final Project**

##  Project Overview
This project implements an end-to-end data science pipeline that collects movie reviews from multiple sources, stores them in a relational database, performs sentiment analysis using both Python and R, and generates comprehensive visual reports. The goal is to analyze the **IMDb Top 1000 movies** using a multi-language scripting approach.

## Key Features
* **Multi-Language Integration:** Orchestrated via **Bash**, utilizing **Python** for data engineering, **SQL** for storage, and **R** for statistical analysis.
* **Automated Pipeline:** A single script (`run_movie_analysis_pipeline.sh`) executes the entire workflow.
* **OOP Design:** Object-Oriented Programming used for data cleaning and integration.
* **Sentiment Analysis:** Hybrid approach using Python's `TextBlob` and R's `sentimentr`.

## 📂 Project Structure
```text
movie_sentiment_pipeline/
│
├── run_movie_analysis_pipeline.sh          # ORCHESTRATOR (Main Entry Point)
│
├── scripts/
│   ├── fix_install.py                     # Environment Setup
│   ├── 01_data_collection.py              # Data Generation (Synthetic)
│   ├── 02_database_setup.sql              # Database Schema
│   ├── test_db_setup.py                   # SQL Execution Wrapper
│   ├── 03_data_integration.py             # ETL Process (Python OOP)
│   ├── 04_sentiment_analysis.R            # Text Mining (R)
│   ├── 05_visualization_dashboard.py      # Visualization (Matplotlib/Seaborn)
│   └── 06_final_report_generator.py       # Final Reporting
│
├── data/                                  # Data Storage (Git ignored)
├── reports/                               # Generated Outputs
└── requirements.txt                       # Dependencies

Installation & Prerequisites
Prerequisites
Python 3.x

R (Add to PATH)

Git Bash (for Windows execution)

Setup
Clone or download the project repository.

Install Python dependencies:

Bash

pip install -r requirements.txt
Install R packages: (Automatically handled by the pipeline, but required packages are: tidyverse, sentimentr, RSQLite, tidytext).

▶Usage
To run the entire analysis from start to finish, open your terminal in the movie_sentiment_pipeline directory and run:

Bash

bash run_movie_analysis_pipeline.sh
This command will automatically:

Install missing dependencies (Python & R).

Generate synthetic dataset (IMDb & Reviews).

Create SQLite database and tables.

Clean and insert data.

Execute Sentiment Analysis in R.

Generate Visual Dashboard and PDF-ready Markdown Report.

📊 Outputs
Check the reports/ directory for:

FINAL_REPORT.md: Detailed answers to research questions (e.g., Genres with highest sentiment, Critics vs Audience analysis).

visualizations/: Generated plots (Sentiment Distribution, WordClouds, Sentiment vs IMDb Rating, etc.).

Learning Outcomes
This project demonstrates proficiency in:

Pipeline Orchestration (Bash)

Database Management (SQL)

Data Engineering & OOP (Python)

Statistical Analysis (R)