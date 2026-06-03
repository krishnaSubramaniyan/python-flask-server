from webapp.app import db
from flask_login import UserMixin

class Users(db.Model, UserMixin):
    __tablename__ = 'Users'

    uid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.Integer, nullable=False)
    password = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f"User: {self.username}"

    def get_id(self):
        return self.uid