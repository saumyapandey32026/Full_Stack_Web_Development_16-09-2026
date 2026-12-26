import os
from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Student, Course, Task

# ==============================================================================
# 1. FLASK & DATABASE SETUP (Fix 5-Step Formula)
# ==============================================================================
current_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
# Database file ka rasta set karna (isi folder me 'portal.sqlite3' banegi)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///" + os.path.join(current_dir, "portal.sqlite3")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# models.py wale 'db' ko Flask app se jodna
db.init_app(app)

# App context push karke tables create karna (sirf pehli baar tables banata hai)
with app.app_context():
    db.create_all()


# ==============================================================================
# 2. MAIN DASHBOARD ROUTES (Read & Create Students/Courses + Many-to-Many Enroll)
# ==============================================================================

# [READ] Homepage ('/' matlab main darwaza)
@app.route('/', methods=['GET'])
def index():
    # ORM Query: Saare students aur saare courses database se nikalna
    all_students = Student.query.all()
    all_courses = Course.query.all()
    return render_template('index.html', students=all_students, courses=all_courses)

# [CREATE] Naya Student add karna (POST request kyunki form se data aa raha hai)
@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name')
    email = request.form.get('email')

    # Naya Student object banakar session me add aur commit karna
    new_student = Student(name=name, email=email)
    db.session.add(new_student)
    db.session.commit()  # Commit ke bina database me save nahi hoga!

    return redirect(url_for('index'))

# [CREATE] Naya Course add karna
@app.route('/add_course', methods=['POST'])
def add_course():
    code = request.form.get('code')
    title = request.form.get('title')

    new_course = Course(code=code, title=title)
    db.session.add(new_course)
    db.session.commit()

    return redirect(url_for('index'))

# [MANY-TO-MANY LINK] Student ko Course me Enroll karna
@app.route('/enroll', methods=['POST'])
def enroll_student():
    student_id = request.form.get('student_id')
    course_id = request.form.get('course_id')

    # Primary Key se dono objects ko database se dhoondhna
    student = Student.query.get(student_id)
    course = Course.query.get(course_id)

    # Jaadu dekhein: Humein Enrollment table ko haath bhi nahi lagana pada!
    # Seedhe list ki tarah .append() karne se SQLAlchemy beech wali table me IDs daal dega.
    if student and course and course not in student.courses:
        student.courses.append(course)
        db.session.commit()

    return redirect(url_for('index'))


# ==============================================================================
# 3. ONE-TO-MANY ROUTES (Ek Student ke Tasks ka Full CRUD)
# ==============================================================================

# [READ] Ek specific student ka profile aur uske saare tasks dikhana
@app.route('/student/<int:student_id>', methods=['GET'])
def student_detail(student_id):
    # .get_or_404() agar ID galat ho to khud 404 error dikha deta hai
    student = Student.query.get_or_404(student_id)
    return render_template('student_detail.html', student=student)

# [CREATE] Student ke liye naya Task add karna (One-to-Many)
@app.route('/student/<int:student_id>/add_task', methods=['POST'])
def add_task(student_id):
    title = request.form.get('title')
    status = request.form.get('status')

    # ForeignKey (student_id) pass karke task ko us student se joda ja raha hai
    new_task = Task(title=title, status=status, student_id=student_id)
    db.session.add(new_task)
    db.session.commit()

    return redirect(url_for('student_detail', student_id=student_id))

# [UPDATE - Part A] Purana data bhara hua Edit form dikhana (GET)
@app.route('/task/<int:task_id>/edit', methods=['GET'])
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)
    return render_template('edit_task.html', task=task)

# [UPDATE - Part B] Form se aaye naye data ko database me update karna (POST)
@app.route('/task/<int:task_id>/update', methods=['POST'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    
    # Seedhe object ke variables badal kar commit kar dena (add ki zaroorat nahi)
    task.title = request.form.get('title')
    task.status = request.form.get('status')
    db.session.commit()

    # backref='student' ka use karke wapas usi student ke page par redirect karna
    return redirect(url_for('student_detail', student_id=task.student_id))

# [DELETE] Task ko database se hamesha ke liye mitana
@app.route('/task/<int:task_id>/delete', methods=['GET'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    s_id = task.student_id  # Delete karne se pehle student_id bacha kar rakh li

    db.session.delete(task)
    db.session.commit()

    return redirect(url_for('student_detail', student_id=s_id))


# ==============================================================================
# 4. REST API ROUTE (Mobile App ya External Program ke liye Raw JSON Data)
# ==============================================================================
@app.route('/api/students', methods=['GET'])
def api_students():
    students = Student.query.all()
    output = []
    for s in students:
        # Har student ke courses aur tasks ko bhi JSON list me badalna
        student_data = {
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "enrolled_courses": [c.code for c in s.courses],
            "total_tasks": len(s.tasks)
        }
        output.append(student_data)
    
    # HTML ki jagah pure JSON return karna hi is route ko API banata hai
    return jsonify({"count": len(output), "students": output})


if __name__ == '__main__':
    app.run(debug=True)
