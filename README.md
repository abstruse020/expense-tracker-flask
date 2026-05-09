# Expense Tracker (basic Flask)

Simple Flask app that collects expense entries and stores them in a CSV file.
Using uv to manage environments

Quick start:

```bash
uv sync
# then either
uv run flask run
# or (not tested)
source .venv/bin/activate
python app.py
```

Open http://127.0.0.1:5000/ in your browser.

Files:
- [app.py](app.py) - main Flask app
- [templates/index.html](templates/index.html) - form
- [templates/entries.html](templates/entries.html) - list saved entries
- [data/expenses.csv](data/expenses.csv) - CSV storage (created automatically)
