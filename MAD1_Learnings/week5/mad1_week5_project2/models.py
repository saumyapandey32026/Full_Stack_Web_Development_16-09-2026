from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy ka object banaya (ise app.py me Flask app se jodenge)
db = SQLAlchemy()

# ==============================================================================
# 1. SECONDARY / ASSOCIATION TABLE (Many-to-Many ke liye)
# ==============================================================================
# Rule: Jab do tables ke beech Many-to-Many rishta ho (jaise Student aur Course),
# to beech me ek teesri table banti hai jo sirf dono ki Primary Keys ki jodi rakhti hai.
class Enrollment(db.Model):
    __tablename__ = 'enrollment'
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), primary_key=True)


# ==============================================================================
# 2. STUDENT MODEL (Parent Table)
# ==============================================================================
class Student(db.Model):
    __tablename__ = 'student'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

    # --- RELATIONSHIP 1: One-to-Many (Ek Student -> Kai Tasks) ---
    # 'Task' capital me hai kyunki ye Python Class ka naam hai.
    # backref='student' ka jaadu: kisi task se ulta student nikalne ke liye 'task.student' likh sakte hain.
    # cascade='all, delete' ka matlab: agar Student delete hua, to uske saare tasks bhi khud delete ho jayenge.
    tasks = db.relationship('Task', backref='student', cascade='all, delete')

    # --- RELATIONSHIP 2: Many-to-Many (Kai Students <-> Kai Courses) ---
    # secondary='enrollment' batata hai ki rishte ki parchi 'enrollment' table me hai.
    # Isse 'student.courses' se student ke courses aur 'course.students' se course ke students milenge.
    courses = db.relationship('Course', secondary='enrollment', backref='students')


# ==============================================================================
# 3. COURSE MODEL (Many-to-Many ka doosra hissa)
# ==============================================================================
class Course(db.Model):
    __tablename__ = 'course'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    code = db.Column(db.String(20), unique=True, nullable=False)  # Jaise: CS1001
    title = db.Column(db.String(100), nullable=False)             # Jaise: MAD 1


# ==============================================================================
# 4. TASK MODEL (One-to-Many ka 'Many' / Child hissa)
# ==============================================================================
class Task(db.Model):
    __tablename__ = 'task'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(150), nullable=False)
    status = db.Column(db.String(20), default='Pending')

    # Rule: ForeignKey hamesha 'Many' wali table me lagti hai aur table ka naam lowercase ('student.id') hota hai.
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
