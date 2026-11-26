from database_tables import db_engine, Learner

class Examiner(db_engine.Model):
    __tablename__ = 'examiners'
    prof_id = db_engine.Column(db_engine.Integer, primary_key=True)
    prof_name = db_engine.Column(db_engine.String(100), nullable=False)
    
    # Ek teacher ke kayi papers (Ye ek list return karega)
    papers = db_engine.relationship('QuestionPaper', backref='creator')

class QuestionPaper(db_engine.Model):
    __tablename__ = 'question_papers'
    paper_id = db_engine.Column(db_engine.Integer, primary_key=True)
    subject = db_engine.Column(db_engine.String(100), nullable=False)
    
    # Many side par ForeignKey lagti hai
    examiner_id = db_engine.Column(db_engine.Integer, db_engine.ForeignKey('examiners.prof_id'))
