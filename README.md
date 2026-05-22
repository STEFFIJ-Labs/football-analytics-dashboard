# Football Analytics Dashboard

**STEFFIJ-Labs** | Tactical Formation Visualizer and Player Movement Simulator

## Description

Interactive football analytics dashboard built with Python and Streamlit.
Visualizes tactical formations, player roles, heatmaps, and movement simulations
based on professional football data standards (StatsBomb coordinate system).

## Features

- Interactive formation visualizer (4-4-2, 4-3-3, 4-2-3-1, 3-5-2)
- All professional player roles with functional variants
- Role-based heatmap simulation
- Player movement and distance tracking per role

## Tech Stack

# ⚽ Football Analytics Dashboard

Tactical football analytics dashboard with formation visualizer.

## 💻 Tech Stack

* 🐍 **Python 3.11**: Base programming language for core logic.
* 🌐 **Streamlit**: Web application framework used to build the dashboard interface.
* 🟢 **mplsoccer**: Graphics library for drawing tactical pitches with Matplotlib.
* 📊 **Plotly**: Interactive graphing library for dynamic visual boards and tooltips.
* 🔢 **Pandas / NumPy**: Libraries used for data manipulation and numerical operations.

## 📁 Project Structure

```text
football-analytics-dashboard/
├── .gitignore                 # Specifies untracked files to ignore
├── app.py                     # Main Streamlit application
├── README.md                  # Project description and documentation
├── requirements.txt           # Python dependencies
├── assets/                    # Folder for future images or CSS
├── data/                      # Folder for data storage
└── modules/                   # Folder for logical modules
## Installation

git clone https://github.com/STEFFIJ-Labs/football-analytics-dashboard.git
cd football-analytics-dashboard
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py

## Author

Stefania Julin | STEFFIJ-Labs
