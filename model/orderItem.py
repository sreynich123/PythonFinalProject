from app import db


class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'))
    product_name = db.Column(db.String(100), nullable=False) # Ensure this exists!
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)