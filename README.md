# Pac-Man: A Reactive Agent

A Pac-Man agent that tracks a hidden ghost with a Hidden Markov Model (HMM) and acts on its belief state. 2nd project of Autonomous Intelligent Agents (2026/2027).

## Installation

Make sure Python 3.10 is installed before creating the virtual environment.

1. Clone and enter the repository fold:

```bash
git clone https://github.com/AdrielFoppa/Project_1-Pacman.git
cd Project_2_Pacman
```

2. Create a virtual environment with Python 3.10:

```bash
py -3.10 -m venv .venv
```

On macOS or Linux, use `python3.10 -m venv .venv` instead.

3. Activate the environment. Use the command for your terminal:

   - Windows Git Bash: `source .venv/Scripts/activate`
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
   - macOS or Linux: `source .venv/bin/activate`

4. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

With the environment activated, from the project folder:

```bash
python pacman.py
```
