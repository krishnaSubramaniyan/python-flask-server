from webapp.app import db

class Todo(db.Model):
    __classname__ = 'Todo'

    tid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    uid = db.Column(db.Integer, nullable=False)
    taskname = db.Column(db.String, nullable=False)
    taskstatus = db.Column(db.String, default="Pending")

    def __repr__(self):
        return f'task : {self.taskname} |  status: {self.taskstatus}'

    def get_id(self):
        return self.tid
