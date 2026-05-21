# Running the Events Dashboard with Docker Desktop

This guide covers installing and running the **static dashboard** (`index.html` + data) using [Docker Desktop](https://www.docker.com/products/docker-desktop/) on macOS or Windows.

The Docker image serves the dashboard with nginx. Refreshing attendance data still uses **`fetch_data.py` on your computer** (see the main `README.md`); only the viewer runs in Docker.

---

## Prerequisites

1. **Docker Desktop** installed and **running** (whale icon in the menu bar or system tray shows “Docker Desktop is running”).
2. A copy of this project folder that includes **at minimum**:
   - `Dockerfile`
   - `docker-compose.yml`
   - `nginx-dashboard.conf`
   - `index.html`
   - `fluro_events.json` (needed for **build** and for the compose **volume mount**)
   - `abba-pater-logo.png`

If `fluro_events.json` or the logo are missing, the image **build will fail** until you generate or add them locally.

---

## Quick start (recommended)

Open **Terminal** (macOS) or **PowerShell** / **Command Prompt** (Windows), then:

```bash
cd /path/to/AttendanceTool
docker compose up --build
```

- First run: Docker pulls the base nginx image and builds `attendance-tool-dashboard:latest`.
- When you see nginx logs without errors, open a browser:

**http://localhost:8080/**

(or `http://localhost:8080/index.html`)

To stop the container: press **Ctrl+C** in that terminal.

To run detached (in the background):

```bash
docker compose up -d --build
```

Stop it later:

```bash
docker compose down
```

---

## What Docker Compose does

- Maps **host port 8080** to **container port 80** (matches the usual “open on 8080” workflow from the main README).
- **Mounts** `./fluro_events.json` read-only into the container. After you run `python fetch_data.py` on your machine, reload the browser to see updated charts and tables—**no image rebuild required** for data-only changes.

`index.html` and `abba-pater-logo.png` are **baked into the image** at build time. If you change those files, rebuild:

```bash
docker compose up --build
```

---

## Build and run without Compose

```bash
cd /path/to/AttendanceTool
docker build -t attendance-tool-dashboard .
docker run --rm -p 8080:80 attendance-tool-dashboard
```

Without a volume mount, the dashboard uses the `fluro_events.json` copied at **build** time only. After refreshing data locally, rebuild the image (or prefer `docker compose` with the mounted JSON).

Example with a bind mount without Compose:

```bash
docker run --rm -p 8080:80 \
  -v "$(pwd)/fluro_events.json:/usr/share/nginx/html/fluro_events.json:ro" \
  attendance-tool-dashboard
```

On Windows PowerShell, use the full path to `fluro_events.json` inside the `-v` argument instead of `$(pwd)` if needed.

---

## Docker Desktop checks

| Issue | What to try |
|--------|--------------|
| `Cannot connect to the Docker daemon` / `error during connect` | Start **Docker Desktop** and wait until it finishes starting; try the command again. |
| Port **8080** already in use | Change the left side of the port mapping in `docker-compose.yml` (e.g. `"9090:80"`) or stop whatever is using 8080. |
| Build error: missing `fluro_events.json` / logo | Run `fetch_data.py` from the main README, or copy the assets into the project folder before `docker compose build`. |
| Blank or “Could not load data” in the dashboard | Ensure `fluro_events.json` exists next to `docker-compose.yml` (compose mounts it) and reload the page. |

Health check URL (inside the container on port 80; from the host use 8080):

```text
http://localhost:8080/health
```

You should see the plain response `ok`.

---

## Notes on secrets and tooling

The dashboard image **does not** include `.fluro_token`, `browser_session/`, or `fetch_data.py`. Those stay on your host when you refresh data from Fluro. Do not copy credentials into the image unless you deliberately change the Dockerfile and accept the security implications.

---

## Summary

| Step | Action |
|------|--------|
| 1 | Install and start **Docker Desktop**. |
| 2 | `cd` into the project folder. |
| 3 | `docker compose up --build` |
| 4 | Browser → **http://localhost:8080/** |
| 5 | After new data → `python fetch_data.py`, then reload the dashboard. |

For Python setup and Fluro login (first-time and daily refresh), continue to follow the main **`README.md`**.
