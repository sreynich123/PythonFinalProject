from app import db

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    category = db.Column(db.String(80))
    # Use Float. Removed unique=True
    cost = db.Column(db.Float, nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(255))
    # Stock should be an Integer for math/logic
    stock = db.Column(db.Integer, default=0)
    description = db.Column(db.Text)