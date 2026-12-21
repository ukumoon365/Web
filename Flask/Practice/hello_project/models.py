from hello_project import db

class Question(db.Model):
    id = db.Column(db.Integer , primary_key = True)
    subjet = db.Column(db.String(200), nullable = False)
    content = db.Column(db.Text(), nullable = False)
    create_data = db.Column(db.DateTime(), nullable = False)

class Answer(db.Model):
    id = db.Column(db.Integer , primary_key = True)
    subjet = db.Column(db.String(200), 
                       db.ForeignKey('question.id', ondelete='CASCADE'))
    qestion = db.relationship('Question', backref = db.backref('answer_set'))
    content = db.Column(db.Text(), nullable = False)
    create_data = db.Column(db.DateTime(), nullable = False)


