# scripts/fix_install.py
import sys
import subprocess
import os

print("--- STARTING ENVIRONMENT SETUP ---")

current_python = sys.executable
print(f"Active Python Path: {current_python}")

packages = ["seaborn", "matplotlib", "wordcloud", "pandas", "scipy", "scikit-learn", "textblob", "fpdf"]

print(f"\nThe following packages will be installed in this Python environment: {', '.join(packages)}")

try:
    subprocess.check_call([current_python, "-m", "pip", "install"] + packages)
    print("\n ALL PACKAGES INSTALLED SUCCESSFULLY!")
    print("Environment is ready for the pipeline execution.")
except Exception as e:
    print(f"\n Error occurred during installation: {e}")

