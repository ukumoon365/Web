from . import db

class Todo(db.Model):
    index = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(200), nullable = False)
    content = db.Column(db.Text, nullable=False)