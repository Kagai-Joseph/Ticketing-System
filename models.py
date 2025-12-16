from . import db
from flask_login import UserMixin
from sqlalchemy import func


class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    description = db.Column(db.String(10000))
    status = db.Column(db.String(20), default='Open')
    priority = db.Column(db.String(20))
    created_at = db.Column(db.DateTime(timezone=True), default=func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    firstName = db.Column(db.String(150))
    password = db.Column(db.String(150))
    role = db.Column(db.String(20), default='User')
    tickets = db.relationship('Ticket') 

   
      