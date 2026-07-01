@echo off
echo ==========================================
echo Starting Candidate Data Transformer...
echo ==========================================

echo [1/3] Checking and installing requirements...
pip install -r requirements.txt -q

echo.
echo [2/3] Running Transformation Pipeline...
python main.py --csv sample_inputs/recruiter.csv --github sample_inputs/github.json --config custom_config.json --output final_candidate.json --out-csv final_candidate.csv

echo.
echo [3/3] Pipeline Complete!
echo ==========================================
pause