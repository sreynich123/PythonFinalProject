from app import db  # Ensure 'db' is imported from your main app/extension file
from datetime import datetime


class Order(db.Model):
    __tablename__ = 'order'  # Good practice to define table name
    id = db.Column(db.Integer, primary_key=True)
    date_time = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.Integer, default=0)

    # Relationship to OrderItem
    items = db.relationship('OrderItem', backref='order', lazy=True)