import os
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

# 1. Database file ka exact path (URL) set karna
current_dir = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///" + os.path.join(current_dir, "portal.sqlite3")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 2. Flask-SQLAlchemy initialize karna aur app se jodna
db = SQLAlchemy()
db.init_app(app)

# 3. Model (Table) banana
class ExamSubject(db.Model):
    __tablename__ = 'exam_subjects'
    sub_id = db.Column(db.Integer, primary_key=True)
    sub_name = db.Column(db.String(100), nullable=False)
    total_marks = db.Column(db.Integer, nullable=False)

class User(db.Model):
    __tablename__ = 'exam_subjects'
    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String, nullable=False)

# Database file aur tables create karna
# with app.app_context():
#     db.create_all()

# Ye code sirf ek baar chalta hai jab database khali hota hai (Admin banane ke liye)
with app.app_context():
    db.create_all()
    
    # Check karo ki kya Admin pehle se bana hai?
    existing_admin = User.query.filter_by(role='admin').first()
    if not existing_admin:
        default_admin = User(username='admin', password='123', role='admin')
        db.session.add(default_admin)
        db.session.commit()


# Main Route: Form se data lena (Add/Commit) aur Jinja ko bhejna (Query.all)
@app.route('/', methods=['GET', 'POST'])
def manage_subjects():
    # 4. ADD & COMMIT: Jab user HTML form submit kare
    if request.method == 'POST':
        name_from_form = request.form.get('subject_name')
        marks_from_form = request.form.get('marks')
        
        new_sub = ExamSubject(sub_name=name_from_form, total_marks=int(marks_from_form))
        db.session.add(new_sub)
        db.session.commit()
        return redirect('/')

    # 5. QUERY.ALL: Database se saara data nikaal kar Jinja2 HTML ko bhejna
    all_subjects = ExamSubject.query.all()
    return render_template('subjects.html', subjects_list=all_subjects)

if __name__ == '__main__':
    app.run(debug=True)