#!/bin/bash
# This script starts the Streamlit dashboard.
# Make sure you have installed the dependencies using 'uv sync' first.

# Get the directory of the script
SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

# Run the dashboard
cd "$SCRIPT_DIR"
streamlit run dashboard.py