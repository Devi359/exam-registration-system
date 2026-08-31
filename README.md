                            Exam Registration System

 Project Overview

The **Exam Registration System** is a web-based application developed using **Python Flask and SQLite** to simplify and manage the examination registration process.

The system allows students to enter their examination details through a user-friendly registration form. The submitted information is stored in an SQLite database and can be viewed and managed through the registered students page.

 Objectives

* Simplify the examination registration process
* Reduce manual registration work
* Store student examination details efficiently
* Provide a simple and user-friendly web interface
* Manage registered student information
* Allow administrators to view and delete registration records

 Key Features

* 📝 Student examination registration
* 👤 Student information management
* 📅 Examination start and end date selection
* 💾 SQLite database storage
* 📋 View registered students
* 🗑️ Delete registration records
* 🎨 Modern glassmorphism user interface
* 🖼️ Background image design
* 📱 Responsive web interface

 Technologies Used

* **Python**
* **Flask**
* **SQLite**
* **HTML5**
* **CSS3**
* **Jinja2**

 System Workflow

1. Student opens the Exam Registration System.
2. Student enters the required personal and examination details.
3. Student selects the registered course.
4. Student provides examination start and end dates.
5. The registration form is submitted.
6. Flask processes the submitted information.
7. Registration details are stored in the SQLite database.
8. A registration success page displays the submitted details.
9. Registered students can be viewed from the registrations page.
10. Registration records can be deleted when required.

 Project Structure

```text
Exam-Registration-System/
│
├── app.py
│
├── templates/
│   ├── index.html
│   └── registrations.html
│
├── regis.jpg
├── exam_img.avif
│
└── README.md
```

 Database

The application uses **SQLite** to store student examination registration details.

 Registration Fields

* Student Name
* Registration Number
* Course
* Exam Start Date
* Exam End Date
* Comment

 How to Run the Project

1. Install Flask

```bash
pip install flask
```

2. Run the application

```bash
python app.py
```

 3. Open the application

Open the following address in your browser:

```text
http://127.0.0.1:5000/
```

 Application Pages

 Exam Registration Form

Students can enter their registration details and submit the examination registration form.

 Registration Success Page

After successful registration, the submitted student details are displayed.

 Registered Students

The system displays all registered students in a structured table and provides an option to delete registration records.

 Developer

**Devi P**

B.E. Computer Science and Engineering

---

 **Exam Registration System – A simple Flask-based web application for managing examination registrations.**
