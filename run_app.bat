@echo off
echo Starting Smart AI Farming Platform...
echo.
call .venv\Scripts\activate
python -m streamlit run app.py
pause
