@echo off
TITLE Entertainment News Recommender
echo Starting the Entertainment News Recommender...

:: Check if virtual environment exists and activate it
if exist venv\Scripts\activate (
    echo Activating virtual environment...
    call venv\Scripts\activate
) else (
    echo [WARNING] Virtual environment 'venv' not found. Running with system python.
)

:: Check for dependencies (optional but helpful)
:: pip install -r requirements.txt

:: Run the Streamlit app
echo Launching Streamlit app...
streamlit run app.py

:: Keep window open if it crashes
pause
