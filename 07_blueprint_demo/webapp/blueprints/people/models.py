from webapp.app import db

class Person(db.Model):
    __tablename__ = 'person'
    pid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    job = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f"PERSON: {self.name}  |  JOB: {self.job}"

    def get_id(self):
        return self.pid