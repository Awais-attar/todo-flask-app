from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# =========================
# MYSQL CONFIGURATION
# =========================

app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1111'
app.config['MYSQL_DB'] = 'todo_app'

mysql = MySQL(app)

# =========================
# HOME PAGE
# =========================

@app.route('/')
def index():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM tasks")

    tasks = cur.fetchall()

    cur.close()

    return render_template('index.html', tasks=tasks)

# =========================
# ADD TASK
# =========================

@app.route('/add', methods=['POST'])
def add_task():

    title = request.form['title']
    priority = request.form['priority']
    due_date = request.form['due_date']

    # FIX EMPTY DATE
    if due_date == "":
        due_date = None

    cur = mysql.connection.cursor()

    cur.execute(
        """
        INSERT INTO tasks
        (title, priority, due_date, status)

        VALUES(%s, %s, %s, %s)
        """,
        (title, priority, due_date, 'Pending')
    )

    mysql.connection.commit()

    cur.close()

    return redirect('/')

# =========================
# COMPLETE TASK
# =========================

@app.route('/complete/<int:id>')
def complete_task(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "UPDATE tasks SET status='Completed' WHERE id=%s",
        [id]
    )

    mysql.connection.commit()

    cur.close()

    return redirect('/')

# =========================
# DELETE TASK
# =========================

@app.route('/delete/<int:id>')
def delete_task(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM tasks WHERE id=%s",
        [id]
    )

    mysql.connection.commit()

    cur.close()

    return redirect('/')

# =========================
# RUN APP
# =========================

if __name__ == '__main__':
    app.run(debug=True)