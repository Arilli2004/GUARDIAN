#!/bin/bash
echo "=============================================="
echo "STARTING GUARDIAN AI RISK MANAGER"
echo "=============================================="
echo "Checking dependencies..."
pip install -r requirements.txt --quiet
echo "Launching Application..."
cd guardian
streamlit run app.py
