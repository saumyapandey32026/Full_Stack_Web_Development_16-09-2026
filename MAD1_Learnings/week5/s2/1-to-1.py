from database_tables import db_engine, Learner
class Candidate(db_engine.Model):
    __tablename__ = 'candidates'
    cand_id = db_engine.Column(db_engine.Integer, primary_key=True)
    name = db_engine.Column(db_engine.String(100), nullable=False)
    
    # Python level link (uselist=False ka matlab 1-to-1)
    hall_ticket = db_engine.relationship('AdmitCard', backref='owner', uselist=False)

class AdmitCard(db_engine.Model):
    __tablename__ = 'admit_cards'
    card_id = db_engine.Column(db_engine.Integer, primary_key=True)
    exam_center = db_engine.Column(db_engine.String(100), nullable=False)
    
    # Database level link (unique=True lagane se ek student ke 2 card nahi banenge)
    candidate_id = db_engine.Column(db_engine.Integer, db_engine.ForeignKey('candidates.cand_id'), unique=True)
