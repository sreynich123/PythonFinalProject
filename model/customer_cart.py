from operator import index

from app import db


class Customer_cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id =  db.Column(db.Integer,index=True)
    product_id = db.Column(db.Integer, index=True)
    quantity = db.Column(db.Integer)