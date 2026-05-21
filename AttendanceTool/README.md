# Abba Pater Church — Events Dashboard

Live attendance dashboard powered by the Fluro API.

---

## What This Does

1. **Fetches** event attendance data from Fluro across all configured group IDs
2. **Saves** the results as `fluro_events.csv` (backup / spreadsheet use)
3. **Converts** the CSV to `fluro_events.json` (feeds the dashboard)
4. **Dashboard** (`index.html`) reads the JSON and renders charts, KPIs, and a searchable table

---

## Project Files

| File | Purpose |
|---|---|
| `fetch_data.py` | Main script — fetches data, saves CSV + JSON |
| `index.html` | Events dashboard (open in browser) |
| `fluro_events.csv` | Raw exported data |
| `fluro_events.json` | Dashboard data source (auto-generated) |
| `.fluro_token` | Cached bearer token (auto-created, do not commit) |
| `browser_session/` | Saved Playwright login session (auto-created) |
| `abba-pater-logo.png` | Church logo used by the dashboard |

---

## First-Time Setup

### 1. Install Python dependencies

```bash
pip install requests playwright
playwright install chromium
```

### 2. Run the script for the first time

```bash
cd /Users/jorgel.herrera/Downloads/AttendaceTool
python fetch_data.py
```

A browser window will open and navigate to the Fluro page.
**Log in to Fluro** if prompted. The script will automatically capture the
bearer token from the network traffic and save it to `.fluro_token`.

The login session is saved in `browser_session/` so **you only need to log
in once**. Future runs will be fully automatic.

---

## Everyday Usage

### Refresh data + update dashboard

```bash
python fetch_data.py
```

Then reload the browser tab showing the dashboard.

### Run the dashboard

```bash
python -m http.server 8080
```

Open → **http://localhost:8080/index.html**

> To stop the server press `Ctrl + C`

### Do both in one command

```bash
python fetch_data.py && python -m http.server 8080
```

---

## All Command Options

| Command | What it does |
|---|---|
| `python fetch_data.py` | Normal run — auto-token → fetch → CSV → JSON |
| `python fetch_data.py --refresh` | Force a new browser token capture (use when token expires) |
| `python fetch_data.py --token ua-...` | Provide a token manually (also caches it) |
| `python fetch_data.py --skip-fetch` | Skip API fetch, only re-convert existing CSV to JSON |

---

## Token Management

The bearer token is cached in `.fluro_token` and reused automatically on every run.

**When does the token expire?**
Fluro sessions expire after roughly one week. When that happens the script
will print a `401 Unauthorized` error and clear the cache automatically.

**How to get a fresh token:**

```bash
python fetch_data.py --refresh
```

This opens the browser, loads the Fluro page (using your saved session),
captures a new token, and proceeds with the data fetch.

**If the saved session also expired** (you get a Fluro login page):
Log in manually in the browser window that opens. The script will capture
the token once you are logged in.

---

## Configuring the Date Range

Open `fetch_data.py` and edit the `PARAMS` block near the top:

```python
PARAMS = {
    "startDate": "2025-10-31T00:00:00.000Z",
    "endDate":   "2026-12-31T23:59:59.000Z",
}
```

Dates must be in ISO 8601 UTC format (`YYYY-MM-DDTHH:MM:SS.000Z`).

---

## Adding or Removing Groups

The list of Fluro group IDs is in `fetch_data.py` under `GROUP_IDS`:

```python
GROUP_IDS = [
    "67dadc209234ef0036650796",
    "67dadd39c4eb4600367f5d46",
    # ... add or remove IDs here
]
```

Each ID corresponds to a Casa / small group in Fluro.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `401 Unauthorized` | Token expired — run `python fetch_data.py --refresh` |
| `ModuleNotFoundError: requests` | Run `pip install requests` |
| `ModuleNotFoundError: playwright` | Run `pip install playwright && playwright install chromium` |
| Port 8080 already in use | Run `kill $(lsof -ti :8080)` then restart the server |
| Browser opens but no token captured | Make sure you are logged in to Fluro, then re-run |
| Dashboard shows no data | Check that `fluro_events.json` exists and is not empty |
| Dashboard shows only 2025 data | Verify `endDate` in `PARAMS` is set to a future date |

---

## Security Notes

- **Never commit `.fluro_token`** — it contains a live API credential.
- **Never commit `browser_session/`** — it contains your Fluro login cookies.
- Both are listed in `.gitignore` (add them if not already there).
