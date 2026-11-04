import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()
#students table
cur.execute("""
CREATE TABLE IF NOT EXISTS students(
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);
""")
#exams table
cur.execute("""
CREATE TABLE IF NOT EXISTS exams(
    exam_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    duration INTEGER NOT NULL
);
""")
#questions table
cur.execute("""
CREATE TABLE IF NOT EXISTS questions(
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    exam_id INTEGER,
    question TEXT NOT NULL,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    correct_option TEXT,
    FOREIGN KEY(exam_id) REFERENCES exams(exam_id)
);
""")
#result tables
cur.execute("""
CREATE TABLE IF NOT EXISTS results(
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    exam_id INTEGER,
    score INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(exam_id) REFERENCES exams(exam_id)
);
""")

conn.commit()
conn.close()

print("Database Connected and tables created")
