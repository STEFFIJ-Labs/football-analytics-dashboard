# Football Analytics Dashboard

An interactive Streamlit dashboard (**STEFFIJ-Labs | Tactical Analytics**) for visualizing football formations, player roles, and tactical playbooks using static `mplsoccer` pitches and interactive Plotly charts.

## Features

- **Classic Formations (`mplsoccer`):** Static pitch visualizations using StatsBomb coordinates, grass stripes, and color-coded player role overlays.
- **Interactive Formations (`Plotly`):** Interactive pitch views displaying formations, role coordinates, and role descriptions.
- **Manager Playbook:** Dynamic tactical playbook visualizations driven by structured playbook definitions.
- **Tactical Navigation:** Sidebar interface organized around the Tactical Labs views.

## Project Structure

```text
football-analytics-dashboard/
├── assets/                   # Static project assets
├── data/
│   ├── manager_tactics.py    # Manager Playbook tactical definitions
│   └── roles_coordinates.py  # Formation coordinates, role colors, and descriptions
├── modules/
│   ├── pitch.py              # Static pitch rendering (mplsoccer / Matplotlib)
│   └── pitch_plotly.py       # Interactive pitch and dynamic playbook rendering (Plotly)
├── .gitignore
├── app.py                    # Main Streamlit application entry point
├── README.md
└── requirements.txt          # Python dependencies
```

## Tech Stack

- **Python**
- **Streamlit** (dashboard interface and web server)
- **mplsoccer** & **Matplotlib** (static football pitch rendering)
- **Plotly** (interactive formation and playbook visualizations)

## Installation

1. Clone the repository and move into the project folder:

```bash
git clone [https://github.com/STEFFIJ-Labs/football-analytics-dashboard.git](https://github.com/STEFFIJ-Labs/football-analytics-dashboard.git)
cd football-analytics-dashboard
```

2. Create a virtual environment (if Conda is active, run `conda deactivate` first):

Windows (CMD / PowerShell / Git Bash):

```bash
python -m venv venv
```

macOS / Linux:

```bash
python3 -m venv venv
```

3. Activate the virtual environment (verify that `(venv)` appears in your terminal prompt):

Windows (CMD):

```cmd
venv\Scripts\activate
```

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once and retry activation.

Windows (Git Bash):

```bash
source venv/Scripts/activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

4. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Launch the dashboard:

```bash
python -m streamlit run app.py
```

The app will open locally at `http://localhost:8501`.

## Troubleshooting

### `ModuleNotFoundError` (e.g., `No module named 'mplsoccer'`)

This usually happens when a global Python installation or a Conda environment (such as `base`) intercepts the `streamlit` command instead of using the project's `venv`. Run Streamlit directly through the virtual environment's Python executable:

- **Windows (Git Bash):**
  ```bash
  ./venv/Scripts/python.exe -m streamlit run app.py
  ```
- **Windows (CMD / PowerShell):**
  ```powershell
  .\venv\Scripts\python.exe -m streamlit run app.py
  ```
- **macOS / Linux:**
  ```bash
  ./venv/bin/python -m streamlit run app.py
  ```

### Running from VS Code

Select the project virtual environment interpreter in the bottom-right status bar (`venv\Scripts\python.exe` on Windows or `venv/bin/python` on macOS/Linux) so VS Code does not fall back to a global or Conda interpreter.

## Author

Stefania Julin | [STEFFIJ-Labs](https://github.com/STEFFIJ-Labs)
