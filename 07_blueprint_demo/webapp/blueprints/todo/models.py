from webapp.app import db

class Todo(db.Model):
    __tablename__ = 'todos'

    tid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    done = db.Column(db.Boolean, nullable=False)

    def __repr__(self):
        return f"TODO: {self.title} | DONE: {self.done}"

    def get_id(self):
        return self.tid
