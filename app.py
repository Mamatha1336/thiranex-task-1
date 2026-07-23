from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_projects():
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()
    conn.close()
    return projects

@app.route('/')
def home():
    projects = get_projects()
    return render_template('index.html', projects=projects)

if __name__ == '__main__':
    app.run(debug=True)
