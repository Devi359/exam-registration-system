from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# =========================on 
# Database Initialization
# =========================

def init_db():
    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            registration_number TEXT NOT NULL,
            course TEXT NOT NULL,
            exam_start TEXT NOT NULL,
            exam_end TEXT NOT NULL,
            comment TEXT
        )
    """)

    conn.commit()
    conn.close()


# =========================
# Home Page
# =========================

@app.route("/")
def home():
    return render_template("index.html")


# =========================
# Register Student
# =========================

@app.route("/register", methods=["POST"])
def register():

    student_name = request.form.get("student_name")
    registration_number = request.form.get("registration_number")
    course = request.form.get("course")
    exam_start = request.form.get("exam_start")
    exam_end = request.form.get("exam_end")
    comment = request.form.get("comment")

    # Save data into database
    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO registrations
        (student_name, registration_number, course, exam_start, exam_end, comment)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        student_name,
        registration_number,
        course,
        exam_start,
        exam_end,
        comment
    ))

    conn.commit()
    conn.close()

    # Registration Success Page
    return f"""
    <!DOCTYPE html>
    <html lang="en">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>Registration Successful</title>

        <style>

            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}

            body {{
                font-family: Arial, sans-serif;
                min-height: 100vh;
                background-color: rgb(113, 49, 134);

                display: flex;
                justify-content: center;
                align-items: center;

                padding: 20px;
            }}

            .success-container {{
                width: 100%;
                max-width: 600px;

                background-color: rgb(238, 117, 152);

                padding: 40px;

                border-radius: 15px;

                border: 1px solid #222;

                box-shadow:
                    0 5px 25px rgba(0, 0, 0, 0.3);
            }}

            h1 {{
                text-align: center;

                color: #155724;

                background-color: #d4edda;

                padding: 15px;

                border-radius: 8px;

                margin-bottom: 25px;
            }}

            .details {{
                background-color: white;

                padding: 20px;

                border-radius: 10px;
            }}

            .details p {{
                font-size: 16px;

                margin-bottom: 15px;

                color: #222;
            }}

            .details strong {{
                color: #333;
            }}

            .buttons {{
                text-align: center;

                margin-top: 25px;
            }}

            .btn {{
                display: inline-block;

                padding: 11px 18px;

                margin: 5px;

                background-color: #007bff;

                color: white;

                text-decoration: none;

                border-radius: 6px;

                font-weight: bold;
            }}

            .btn:hover {{
                background-color: #0056b3;
            }}

        </style>

    </head>


    <body>

        <div class="success-container">

            <h1>Registration Successful</h1>

            <div class="details">

                <p>
                    <strong>Student Name:</strong>
                    {student_name}
                </p>

                <p>
                    <strong>Registration Number:</strong>
                    {registration_number}
                </p>

                <p>
                    <strong>Course:</strong>
                    {course}
                </p>

                <p>
                    <strong>Exam Start:</strong>
                    {exam_start}
                </p>

                <p>
                    <strong>Exam End:</strong>
                    {exam_end}
                </p>

                <p>
                    <strong>Comment:</strong>
                    {comment}
                </p>

            </div>


            <div class="buttons">

                <a href="http://127.0.0.1:5000/"
                   class="btn">
                    Back to Registration
                </a>

                <a href="http://127.0.0.1:5000/registrations"
                   class="btn">
                    View Registrations
                </a>

            </div>

        </div>

    </body>

    </html>
    """


# =========================
# View Registered Students
# =========================

@app.route("/registrations")
def registrations():

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM registrations")

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "registrations.html",
        records=records
    )


# =========================
# Delete Registration
# =========================

@app.route("/delete/<int:id>", methods=["POST"])
def delete_registration(id):

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM registrations WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/registrations")


# =========================
# Run Application
# =========================

if __name__ == "__main__":

    init_db()

    app.run(debug=True)