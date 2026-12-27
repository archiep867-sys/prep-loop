import csv, json, os, re
from collections import Counter, deque
from functools import lru_cache
from pathlib import Path
import zstandard
from flask import Flask, abort, render_template_string, request

DATA = Path(os.environ.get("STL_DATA_DIR", "../stl-hackathon-2026-grid-starter"))
app = Flask(__name__)

def clean(name):
    return re.sub(r" \(\d+\)$", "", name.strip())

def all_series():
    with open(DATA / "lol" / "series.csv", newline="", encoding="utf-8") as f:
        return sorted(csv.DictReader(f), key=lambda r: r["scheduled_start"], reverse=True)

@lru_cache(maxsize=200)
def final_games(path):
    with zstandard.open(DATA / path, "rt", encoding="utf-8") as f:
        tail = deque(f, maxlen=50)
    for line in reversed(tail):
        for event in reversed(json.loads(line)["events"]):
            games = (event.get("seriesState") or {}).get("games", [])
            if any(g.get("draftActions") for g in games):
                return games
    return []

def scout(team, limit=10):
    games = []
    rows = [r for r in all_series() if team in map(clean, r["teams"].split(" vs ")) and (DATA / r["file"]).exists()]
    for row in rows[:limit]:
        for game in final_games(row["file"]):
            ids = {t["id"] for t in game["teams"] if clean(t["name"]) == team}
            acts = [a for a in game.get("draftActions", []) if a["drafter"]["id"] in ids]
            if acts:
                games.append({k: [a["draftable"]["name"] for a in acts if a["type"] == k] for k in ("ban", "pick")})
    return games

PAGE = """<!doctype html><meta name="viewport" content="width=device-width"><title>Prep Loop</title>
<style>body{background:#090D18;color:#E8EDF7;font:16px system-ui;max-width:640px;margin:auto;padding:16px}
h1,h2{color:#C8AA6E}select,button,textarea{font:inherit;padding:8px}textarea{width:100%;height:160px}</style>
<h1>Prep Loop: scout</h1>
<form><select name="team">{% for t in teams %}<option {{ 'selected' if t == team }}>{{ t }}</option>{% endfor %}</select> <button>Scout</button></form>
{% if team %}<p>{{ games|length }} recent games</p>
{% for title, rows in tables %}<h2>{{ title }}</h2>{% for champ, n in rows %}<div>{{ champ }}: {{ (100 * n / games|length)|round|int }}% ({{ n }})</div>{% endfor %}{% endfor %}
<h2>Paste into the demo</h2><textarea readonly>{% for g in games %}{{ g.ban|join(', ') }} | {{ g.pick|join(', ') }}
{% endfor %}</textarea>{% endif %}"""

@app.route("/")
def home():
    teams = sorted({clean(t) for r in all_series() for t in r["teams"].split(" vs ")})
    team = request.args.get("team")
    if team and team not in teams:
        abort(404)
    games = scout(team) if team else []
    tables = [(title, Counter(c for g in games for c in set(g[key])).most_common(10))
              for title, key in (("Their bans", "ban"), ("Their picks", "pick"))]
    return render_template_string(PAGE, teams=teams, team=team, games=games, tables=tables)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
