#!/bin/bash
# run_movie_analysis_pipeline.sh


export PYTHONIOENCODING=utf-8

mkdir -p logs

LOG_FILE="logs/pipeline_execution_$(date +%Y%m%d_%H%M%S).log"

exec > >(tee -a "$LOG_FILE") 2>&1

echo "=== Starting Movie Sentiment Analysis Pipeline ==="
echo "Start Time: $(date)"
echo "Log File: $LOG_FILE"
echo "==================================================="

echo "[Settings] Searching for Rscript.exe..."
R_PATH=$(find /c/Program\ Files/R -name "Rscript.exe" 2>/dev/null | head -n 1)

if [ -z "$R_PATH" ]; then
    echo "WARNING: R not found automatically! Trying global 'Rscript' command."
    R_CMD="Rscript"
else
    echo "R found at: $R_PATH"
    R_CMD="$R_PATH"
fi

echo "[0/8] Checking directory structure..."
mkdir -p data/raw
mkdir -p data/processed
mkdir -p reports/visualizations

echo "[1/8] Installing required packages and libraries..."
echo "   -> Python packages (fix_install.py)..."
python scripts/fix_install.py

if [ -f "scripts/GapRCode.R" ]; then
    echo "   -> R packages (GapRCode.R)..."
    "$R_CMD" scripts/GapRCode.R
fi

echo "[2/8] Data collection and synthetic data generation..."
python scripts/01_data_collection.py

echo "[3/8] Setting up database schema..."
python scripts/test_db_setup.py

echo "[4/8] Cleaning and integrating data into database..."
python scripts/03_data_integration.py

echo "[5/8] Running Sentiment Analysis with R..."
"$R_CMD" scripts/04_sentiment_analysis.R

echo "[6/8] Generating Visualization Dashboard..."
python scripts/05_visualization_dashboard.py

echo "[7/8] Generating Final Markdown Report..."
python scripts/06_final_report_generator.py

echo "[8/8] Generating PDF Presentation..."
python scripts/generate_presentation.py

echo "==================================================="
echo "Pipeline completed successfully!"
echo "End Time: $(date)"
echo "You can find the outputs in the 'reports/' directory."
echo "Log file saved to: $LOG_FILE"
echo "presentation.pdf is located in the root folder."
echo "==================================================="