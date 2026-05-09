from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import os
from flask import send_from_directory
# from fastapi.staticfiles import StaticFiles

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev'

CSV_PATH = os.path.join(os.path.dirname(__file__), 'data', 'expenses.csv')

# app.mount("/static", StaticFiles(directory="static"), name="static")


def ensure_csv():
    dirpath = os.path.dirname(CSV_PATH)
    os.makedirs(dirpath, exist_ok=True)
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['date', 'description', 'amount', 'category'])


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        date = request.form.get('date', '').strip()
        description = request.form.get('description', '').strip()
        amount = request.form.get('amount', '').strip()
        category = request.form.get('category', '').strip()

        if not date or not description or not amount:
            flash('Please fill date, description and amount.')
            return redirect(url_for('index'))

        try:
            amount_val = float(amount)
        except ValueError:
            flash('Amount must be a number.')
            return redirect(url_for('index'))

        ensure_csv()
        with open(CSV_PATH, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([date, description, f"{amount_val:.2f}", category])

        return redirect(url_for('entries', added='true'))

    return render_template('index.html')


@app.route('/success')
def success():
    return render_template('success.html')


@app.route('/entries')
def entries():
    ensure_csv()
    rows = []
    with open(CSV_PATH, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    return render_template('entries.html', rows=rows)


@app.route('/service-worker.js')
def service_worker():
    return send_from_directory('static', 'service-worker.js')
# ...existing code...


if __name__ == '__main__':
    app.run(debug=True)
