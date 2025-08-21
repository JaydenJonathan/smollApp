from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ----------------------------
# Initialize databases
# ----------------------------
def init_db():
    conn = sqlite3.connect('signins.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS signins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    
def init_bdb():
    conn = sqlite3.connect('btns.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS btns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()
init_bdb()

# ----------------------------
# Main page
# ----------------------------
@app.route('/', methods=['GET'])
def index():
    # fetch from `signins` database
    conn = sqlite3.connect('signins.db')
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM signins")
    rows = cur.fetchall()
    conn.close()

    # fetch from `btns` database
    conn = sqlite3.connect('btns.db')
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM btns")
    btn_rows = cur.fetchall()
    conn.close()

    return render_template('index.html', rows=rows, btn_rows=btn_rows)

# ----------------------------
# Handle name submission
# ----------------------------
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')  # get "name" field from form

    if name:  # if not empty
        conn = sqlite3.connect('signins.db')
        cur = conn.cursor()
        cur.execute('INSERT INTO signins (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
        # redirect to success page
        return redirect(url_for('success'))
    
    # if no name was provided
    return "No name entered", 400

# ----------------------------
# Handle button press
# ----------------------------
@app.route('/button', methods=['POST'])
def btnSb():
    btnState = request.form.get('buttonState')  # get button state
    if btnState:
        conn = sqlite3.connect('btns.db')
        cur = conn.cursor()
        cur.execute('INSERT INTO btns (name) VALUES (?)', (btnState,))
        conn.commit()
        conn.close()
    return "No button state provided", 400



# Success page
# ----------------------------
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(port=8938, debug=True)
