from sqlalchemy import table, column

from app import db


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # This connects brand_id to the 'id' column of the 'brand' table
    brand_id = db.Column(db.Integer, db.ForeignKey('brand.id'), index=True)

    username = db.Column(db.String(128), nullable=False, index=True)
    email = db.Column(db.String(128), nullable=False, unique=True)
    password = db.Column(db.String(128), nullable=False)
    photo = db.Column(db.String(128))

    # Relationship to access brand info directly (e.g., user.brand.name)
    brand = db.relationship('Brand', backref='user_records', lazy=True)