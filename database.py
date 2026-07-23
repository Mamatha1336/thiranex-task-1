import sqlite3

conn = sqlite3.connect('portfolio.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS projects(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
description TEXT
)
''')

cursor.execute("""
INSERT INTO projects(title,description)
VALUES
('Student Attendance System',
'Python based attendance management project'),
('Personal Portfolio Website',
'Full stack portfolio website using Flask')
""")

conn.commit()
conn.close()

print("Database Created")
