from app import db

class Brand(db.Model):
    __tablename__ = 'brand'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True)
    phone = db.Column(db.String(80), nullable=False)
    address = db.Column(db.String(80))
    logo = db.Column(db.String(80), nullable=True)
    description = db.Column(db.String(80))
    # users = db.relationship('User', backref='brand_parent', lazy=True)