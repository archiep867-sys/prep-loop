# Prep Loop

**Live demo:** https://archiep867-sys.github.io/prep-loop/

Guess the draft, play the match, check if you were right.

## The problem
League of Legends coaches make plans before every match, but it's hard to check later which guesses about an opponent were actually right. Old assumptions can carry on for weeks without being tested.

## The solution
Prep Loop turns match prep into a loop:

1. **Scout** the opponent's common picks and bans.
2. **Plan** by predicting their draft and writing your answers to it.
3. **Play** with a match-day checklist and strategy notes.
4. **Learn** by marking what really happened, then see which beliefs hold up over time.

## Features
- Draft board with blue/red side and Fearless Draft tracking
- Prediction scoring compared against the opponent's usual habits
- Match room with role-by-role picks and a team composition score
- Saved match reports with wins and losses
- Load your own match data as text
- Flask app that reads recent picks and bans from GRID pro match data

## About the data
The web demo starts with made-up sample data. Its player profiles and champion ratings are examples only. The Flask app uses real GRID data, which is not included in this repository.

## Setup
**Web demo:** use the live link above, or download the repo and open `index.html`.

**Flask app:** clone https://github.com/cloud9esports/stl-hackathon-2026-grid-starter next to this folder, then run:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python3 app.py

Open http://127.0.0.1:5001

## Legal
Prep Loop isn't endorsed by Riot Games and doesn't reflect its views. League of Legends is a trademark of Riot Games, Inc.

## Run locally

    git clone https://github.com/archiep867-sys/prep-loop.git
    cd prep-loop
    python3 -m http.server 8000

Then open http://localhost:8000

## AI workflow

See [AI_SHOWCASE.md](AI_SHOWCASE.md).
