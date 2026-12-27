# Krikbuzz Live

A cricket dashboard demo built with Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Demo match scoreboard and over display
- Ball-by-ball simulation through `POST /api/next-ball`
- Match-state endpoint: `GET /api/state`
- Match-aware demo commentary: `POST /api/ai-commentary`
- Saved fan predictions: `GET/POST /api/predictions`
- Fan chat: `GET/POST /api/chat`

## Important demo limitations
This project uses simulated local match data. It is **not connected to a real-time cricket data provider**. The commentary helper is rule-based and is **not a real LLM integration**.

## Run locally (Windows)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If PowerShell blocks activation:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Environment
No API keys or secrets are required for the local demo. SQLite database is created automatically.

## Demo test
1. Open the home page.
2. Click **Simulate next ball**; score and recent deliveries update.
3. Submit a winner prediction.
4. Send a fan chat message.
5. Ask the commentary helper a match question.

## Status
Local demo implementation. External live-score integration and production deployment are not included.
