@echo off
cd /d "D:\vibe content copilot"
echo Starting Vibe Content Copilot from D:\vibe content copilot
"%~dp0venv\Scripts\streamlit.exe" run app.py
pause
