from flask import Flask, render_template, redirect, url_for, request, session, flash, jsonify, send_file
import random, csv, datetime
from io import StringIO, BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Change this in production

# Mock user credentials (in real life, you'd use a database)
USERS = {
    "admin": "admin123",
    "toto": "flaskrocks"
}

# -----------------------------
# LOGIN SYSTEM
# -----------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in USERS and USERS[username] == password:
            session['user'] = username
            flash("Login successful!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid credentials. Try again.", "error")
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("You’ve been logged out.", "info")
    return redirect(url_for('login'))


# -----------------------------
# LOGIN PROTECTION DECORATOR
# -----------------------------
from functools import wraps
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user' not in session:
            flash("Please login to continue.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper


# -----------------------------
# MAIN ROUTES
# -----------------------------
@app.route('/')
@login_required
def dashboard():
    stats = {
        "cpu": f"{random.randint(30, 90)}%",
        "storage": f"{random.randint(60, 120)} GB / 256 GB",
        "users": random.randint(20, 120),
        "tasks_pending": random.randint(0, 10),
        "tasks_done": random.randint(10, 50)
    }
    return render_template("index.html", stats=stats, user=session['user'])


@app.route('/about')
@login_required
def about():
    return render_template("about.html", user=session['user'])


@app.route('/analytics')
@login_required
def analytics():
    return render_template("analytics.html", user=session['user'])


@app.route('/reports')
@login_required
def reports():
    return render_template("reports.html", user=session['user'])

@app.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    default_settings = {
        "theme": "light",            # 'light' or 'dark'
        "notifications": True,       # boolean
        "refresh_interval": 30       # seconds
    }

    if 'settings' not in session:
        session['settings'] = default_settings.copy()

    if request.method == 'POST':
        theme = request.form.get('theme', 'light')
        notifications = True if request.form.get('notifications') == 'on' else False
        try:
            refresh_interval = int(request.form.get('refresh_interval', 30))
            if refresh_interval < 5:
                refresh_interval = 5
        except ValueError:
            refresh_interval = 30

        session['settings'] = {
            "theme": theme,
            "notifications": notifications,
            "refresh_interval": refresh_interval
        }
        flash("Settings saved.", "success")
        return redirect(url_for('settings'))

    return render_template('settings.html', user=session['user'], settings=session.get('settings', default_settings))

@app.route('/api/data')
@login_required
def api_data():
    data = {
        "cpu": random.randint(30, 90),
        "users": random.randint(50, 200),
        "tasks": random.randint(10, 100)
    }
    return jsonify(data)

@app.route('/api/theme', methods=['POST'])
def update_theme():
    theme = request.json.get('theme')
    if theme in ['light', 'dark']:
        if 'settings' not in session:
            session['settings'] = {}
        session['settings']['theme'] = theme
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'Invalid theme'}), 400


# -----------------------------
# REPORT DOWNLOADS
# -----------------------------
@app.route('/download/csv')
@login_required
def download_csv():
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(['Time', 'CPU (%)', 'Users', 'Tasks'])
    for i in range(10):
        writer.writerow([
            datetime.datetime.now().strftime("%H:%M:%S"),
            random.randint(30, 90),
            random.randint(50, 200),
            random.randint(10, 100)
        ])
    output.seek(0)
    return send_file(
        BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name='analytics_report.csv'
    )

@app.route('/download/pdf')
@login_required
def download_pdf():
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.setTitle("Analytics Report")

    c.setFont("Helvetica-Bold", 18)
    c.drawString(200, 760, "Analytics Report 📊")

    c.setFont("Helvetica", 12)
    y = 720
    for i in range(10):
        cpu = random.randint(30, 90)
        users = random.randint(50, 200)
        tasks = random.randint(10, 100)
        c.drawString(80, y, f"{datetime.datetime.now().strftime('%H:%M:%S')} | CPU: {cpu}% | Users: {users} | Tasks: {tasks}")
        y -= 20

    c.showPage()
    c.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name='analytics_report.pdf', mimetype='application/pdf')


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
