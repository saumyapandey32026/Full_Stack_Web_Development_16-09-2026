from flask import Flask
from database_tables import db_engine, Learner

# 1. Flask application start karna
web_app = Flask(__name__)

# 2. SQLite database file ka path aur naam batana
web_app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///college_records.sqlite3'
web_app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 3. Database engine ko Flask app ke saath jodna
db_engine.init_app(web_app)

# 4. Asli mein database file aur tables create karna
with web_app.app_context():
    db_engine.create_all()

# 1. HOME PAGE
@web_app.route('/')
def home_page():
    return "Database ready hai! URL mein /add_student likh kar data save karo."

# 2. CREATE (Naya student database mein save karna)
@web_app.route('/add_student')
def create_learner():
    # Step A: Naye student ka object banana
    new_candidate = Learner(full_name="Ananya Sharma", roll_number="IITM2026")
    
    # Step B: Database session mein add aur permanently save (commit) karna
    db_engine.session.add(new_candidate)
    db_engine.session.commit()
    
    return "Ananya Sharma ka data SQLite mein save ho gaya!"

# 3. READ (Database se saare students ko nikaal kar dekhna)
@web_app.route('/show_students')
def read_learners():
    # Table ki saari rows nikaalna
    all_candidates = Learner.query.all()
    
    output = "<h3>Registered Students:</h3>"
    for person in all_candidates:
        output += f"<p>ID: {person.learner_id} | Name: {person.full_name} | Roll No: {person.roll_number}</p>"
    return output

# 4. UPDATE (Kisi student ka naam badalna)
@web_app.route('/update_student')
def update_learner():
    # Roll number se student ko dhoondhna
    target_candidate = Learner.query.filter_by(roll_number="IITM2026").first()
    
    if target_candidate:
        target_candidate.full_name = "Ananya Verma"  # Naam badal diya
        db_engine.session.commit()              # Change ko save kiya
        return "Naam update ho kar Ananya Verma ho gaya!"
    return "Student nahi mila!"

# # 5. DELETE (Kisi student ka record hatana)
@web_app.route('/delete_student')
def delete_learner():
    target_candidate = Learner.query.filter_by(roll_number="IITM2026").first()
    
    if target_candidate:
        db_engine.session.delete(target_candidate)   # Delete mark kiya
        db_engine.session.commit()            # Permanently delete kiya
        return "Student ka record delete ho gaya!"
    return "Delete karne ke liye koi student nahi mila!"

if __name__ == '__main__':
    web_app.run(debug=True)
