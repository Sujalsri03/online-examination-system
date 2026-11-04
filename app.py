from flask import Flask, render_template, request, redirect
import sqlite3



app = Flask(__name__)

# Path for register page
@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students(name,email,password) VALUES(?,?,?)",
            (name,email,password)
        )

        conn.commit()
        conn.close()

        return "Registration Successful"

    return render_template('register.html')


# Path for login page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM students WHERE email=? AND password=?",
            (email, password)
        )

        user = cur.fetchone()

        conn.close()

        if user:
         return redirect('/dashboard')
        else:
         return "Invalid Email or Password"

    return render_template('login.html')

# Path for admin page
@app.route('/admin')
def admin():

    return render_template('admin.html')

# Path for add exam page

@app.route('/add_exam', methods=['GET','POST'])
def add_exam():

    if request.method == 'POST':

        subject = request.form['subject']
        duration = request.form['duration']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        # Check if exam already exists
        cur.execute(
            "SELECT * FROM exams WHERE subject=?",
            (subject,)
        )

        existing_exam = cur.fetchone()

        if existing_exam:
            conn.close()
            return "Exam already exists"

        # Insert only if exam does not exist
        cur.execute(
            "INSERT INTO exams(subject,duration) VALUES(?,?)",
            (subject,duration)
        )

        conn.commit()
        conn.close()

        return "Exam Added Successfully"

    return render_template('add_exam.html')

# Path for dashboard page
@app.route('/dashboard')
def dashboard():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM exams")
    exams = cur.fetchall()

    conn.close()

    return render_template('dashboard.html', exams=exams)



#adding new route to add exams and check exams and students in database
@app.route('/add_question', methods=['GET', 'POST'])
def add_question():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM exams")
    exams = cur.fetchall()

    if request.method == 'POST':

        exam_id = request.form['exam_id']
        question = request.form['question']
        option1 = request.form['option1']
        option2 = request.form['option2']
        option3 = request.form['option3']
        option4 = request.form['option4']
        correct_option = request.form['correct_option']

        cur.execute("""
            INSERT INTO questions
            (exam_id, question, option1, option2, option3, option4, correct_option)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            exam_id,
            question,
            option1,
            option2,
            option3,
            option4,
            correct_option
        ))

        conn.commit()
        conn.close()

        return "Question Added Successfully"

    conn.close()
    return render_template('add_question.html', exams=exams)

#adding start exam route
@app.route('/start_exam/<int:exam_id>', methods=['GET', 'POST'])
def start_exam(exam_id):

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM questions WHERE exam_id=?",
        (exam_id,)
    )

    questions = cur.fetchall()

    if request.method == 'POST':

        score = 0

        for q in questions:

            student_answer = request.form.get(f"q{q[0]}")

            if student_answer == q[7]:
                score += 1

        print("Saving Result:", exam_id, score)

        cur.execute(
            "INSERT INTO results(exam_id, score) VALUES(?, ?)",
            (exam_id, score)
        )

        conn.commit()
        conn.close()

        return f"""
<h1>Exam Result</h1>
<h2>Your Score: {score}/{len(questions)}</h2>

<br>

<a href="/results">
    <button>View All Results</button>
</a>
"""

    conn.close()

    return render_template(
        'start_exam.html',
        questions=questions
    )



#results route
@app.route('/results')
def results():

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("""
    SELECT
        results.result_id,
        exams.subject,
        results.score
    FROM results
    JOIN exams
        ON results.exam_id = exams.exam_id
    """)

    results_data = cur.fetchall()

    conn.close()

    return render_template(
        'results.html',
        results=results_data
    )

if __name__ == '__main__':
    app.run(debug=True)