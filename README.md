# lab-
# Lab Device Service Counter

CS-117 Open-Ended Lab by Haseeb Khalid. This project uses fictional records.

## Run locally

1. Run `python -m http.server 8000 --bind 127.0.0.1` from this folder and open `http://localhost:8000/`.
2. In Developer Tools, open Network and reload. Click **Check missing resource** to see the deliberate 404.
3. Open `devices.sqlite` in DB Browser for SQLite. Run the three statements from `queries.sql` in Execute SQL, one at a time.
4. Run `python backup_estimator.py`. The test cases in `report.md` show inputs and expected results.

See [report.md](report.md) for decisions, output and evidence. The local branch `feature/free-space-warning` contains the estimator feature.
