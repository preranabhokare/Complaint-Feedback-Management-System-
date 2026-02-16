from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ------------------- Database Connection -------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",           # change this to your MySQL username
    password="Ratna@123",  # change this to your MySQL password
    database="feedback_db"
)
cursor = db.cursor()

# ------------------- Routes -------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    feedback_type = request.form['feedback_type']
    message = request.form['message']

    sql = "INSERT INTO feedbacks (name, email, feedback_type, message) VALUES (%s, %s, %s, %s)"
    values = (name, email, feedback_type, message)
    cursor.execute(sql, values)
    db.commit()

    return redirect('/view')

@app.route('/view')
def view():
    cursor.execute("SELECT * FROM feedbacks ORDER BY submitted_at DESC")
    data = cursor.fetchall()
    return render_template('view.html', data=data)

# ------------------- Run Server -------------------
if __name__ == '__main__':
    app.run(debug=True)
