from flask_sqlalchemy import SQLAlchemy

# Ye 'db_engine' humara main translator hai jo Python ko SQLite se jodega
db_engine = SQLAlchemy()

# Ye humari pehli table hai jiska naam 'Learner' hai
class Learner(db_engine.Model):
    __tablename__ = 'learners_data'  # SQLite ke andar table ka asli naam
    
    learner_id = db_engine.Column(db_engine.Integer, primary_key=True)
    full_name = db_engine.Column(db_engine.String(100), nullable=False)
    roll_number = db_engine.Column(db_engine.String(20), unique=True, nullable=False)
