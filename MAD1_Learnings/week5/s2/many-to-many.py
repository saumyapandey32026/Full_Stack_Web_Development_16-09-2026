from database_tables import db_engine, Learner

# 1. Pehli Main Table
class Candidate(db_engine.Model):
    __tablename__ = 'candidates'
    cand_id = db_engine.Column(db_engine.Integer, primary_key=True)
    name = db_engine.Column(db_engine.String(100), nullable=False)

# 2. Doosri Main Table
class CourseExam(db_engine.Model):
    __tablename__ = 'course_exams'
    exam_id = db_engine.Column(db_engine.Integer, primary_key=True)
    course_title = db_engine.Column(db_engine.String(100), nullable=False)

# 3. Teesri Junction Table (Dono ko jodne wali)
class ExamRegistration(db_engine.Model):
    __tablename__ = 'exam_registrations'
    cand_id = db_engine.Column(db_engine.Integer, db_engine.ForeignKey('candidates.cand_id'), primary_key=True)
    exam_id = db_engine.Column(db_engine.Integer, db_engine.ForeignKey('course_exams.exam_id'), primary_key=True)
    marks_obtained = db_engine.Column(db_engine.Integer)  # Extra info bhi rakh sakte hain!


## ❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️ METHOD 2 => bina alag class bnaye for 3rd table

# 1. Beech ka Bridge (Iski alag class nahi banayi)
student_subjects_bridge = db_engine.Table(
    'student_subjects',
    db_engine.Column('cand_id', db_engine.Integer, db_engine.ForeignKey('candidates.cand_id'), primary_key=True),
    db_engine.Column('sub_id', db_engine.Integer, db_engine.ForeignKey('subjects.sub_id'), primary_key=True)
)

# 2. Pehli Class (Student)
class Candidate(db_engine.Model):
    __tablename__ = 'candidates'
    cand_id = db_engine.Column(db_engine.Integer, primary_key=True)
    name = db_engine.Column(db_engine.String(100), nullable=False)
    
    # 'secondary' lagate hi ye seedha Subject se jud gaya!
    enrolled_subjects = db_engine.relationship('Subject', secondary=student_subjects_bridge, backref='enrolled_students')

# 3. Doosri Class (Subject)
class Subject(db_engine.Model):
    __tablename__ = 'subjects'
    sub_id = db_engine.Column(db_engine.Integer, primary_key=True)
    title = db_engine.Column(db_engine.String(100), nullable=False)
