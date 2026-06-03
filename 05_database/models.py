from app import db

class Person(db.Model):
    __tablename__ = 'Person'

    pid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    job = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f'Name: {self.name}, age: {self.age}'