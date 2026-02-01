import json
import requests
from functools import wraps

from alembic.script.write_hooks import module
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, abort
)
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from werkzeug.security import check_password_hash

# ===============================
# Flask App Initialization
# ===============================
app = Flask(__name__)

app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)



# ===============================
# Telegram Config
# ===============================
TELEGRAM_BOT_TOKEN = "7630936920:AAEbEI5iREZ4hnCUS2LEsi4Vd6A_wiI0JcE"
CHAT_ID = "@su413_ounnich"

# Important: Import your models after db is defined
import model


# ===============================
# Login Required Decorator
# ===============================
def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please login first", "danger")
            return redirect(url_for('admin_login'))
        return func(*args, **kwargs)

    return wrapper

import routes
# ===============================
# Frontend Routes
# ===============================
@app.get('/')
def home():
    # Pulling directly from Database
    products = model.Product.query.all()
    return render_template('home.html', products=products)


@app.get('/cart')
def cart():
    return render_template('cart.html')


@app.get('/checkout')
def checkout():
    return render_template('checkout.html')


@app.get('/support')
def support():
    return render_template('support.html')


@app.get('/aboutUS')
def about_us():
    return render_template('aboutUS.html')


@app.get('/product')
def product():
    # Pulling directly from Database
    products = model.Product.query.all()
    return render_template('product.html', products=products)


@app.get('/product/<int:product_id>')
def product_detail(product_id):
    # This replaces the manual list search and handles the 404 automatically
    product = model.Product.query.get_or_404(product_id)

    # FIX: Casting to float to prevent "TypeError: must be real number, not str"
    try:
        price_val = float(product.price)
    except (ValueError, TypeError):
        price_val = 0.0

    product.old_price = round(price_val * 1.2, 2)

    desc = product.description if product.description else ""
    product.full_description = desc + "\n\nMore details..."

    return render_template('product_detail.html', product=product)


# ===============================
# Admin Order Management (Renamed to avoid collision)
# ===============================
# Instead of: from model import order
# Use this:
from model.order import Order


# @app.route('/admin/orders')
# @login_required
# def admin_order_list():
#     # Make sure we are pulling the Class 'Order' from the 'order' module
#     from model.order import Order
#
#     orders = Order.query.order_by(Order.date_time.desc()).all()
#     # Ensure this path matches your folder structure exactly
#     return render_template('admin/order/order.html', orders=orders)


# ===============================
# Place Order (Database + Telegram)
# ===============================
@app.route('/place-order', methods=['POST'])
def place_order():
    form = request.form
    items = json.loads(form.get('cart_item', '[]'))

    if not items:
        flash("Your cart is empty", "warning")
        return redirect(url_for('cart'))

    # 1. Save main order info
    new_order = model.order.Order(status=0)  # 0 = Pending
    db.session.add(new_order)
    db.session.flush()

    full_name = form.get('full_name', 'No Name')
    email = form.get('email', 'No Email')
    phone = form.get('phone', 'No Phone')
    address = form.get('address', 'No Address')

    total = 0
    message = f"🛍 <b>New Order Received!</b>\n\n"
    message += f"👤 Name: {full_name}\n📧 Email: {email}\n📞 Phone: {phone}\n🏠 Address: {address}\n\n"
    message += "<b>Order Items:</b>\n<pre>"

    order_items = []  # Store items for success page

    # 2. Save individual items to OrderItem
    for item in items:
        qty = int(item.get('qty', 1))
        price = float(item.get('price', 0))
        total += qty * price

        order_item = model.OrderItem(
            order_id=new_order.id,
            product_name=item.get('title', 'Product'),
            quantity=qty,
            price=price
        )
        db.session.add(order_item)
        message += f"{item.get('title', 'No Title')[:20]:20} {qty:>3} ${qty * price:>6.2f}\n"

        # Add to order_items list for template
        order_items.append({
            "title": item.get('title'),
            "qty": qty,
            "price": price,
            "subtotal": qty * price
        })

    db.session.commit()  # Save everything to database

    message += f"\nTOTAL: ${total:.2f}</pre>"

    # 3. Send Telegram Notification
    try:
        requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}
        )
    except Exception as e:
        print("Telegram error:", e)

    # ✅ Render order success page
    return render_template('order_success.html',
                           order_id=new_order.id,
                           full_name=full_name,
                           email=email,
                           phone=phone,
                           address=address,
                           total=total,
                           items=order_items)



# ===============================
# Admin Authentication
# ===============================
@app.get('/admin/login')
def admin_login():
    return render_template('admin/login.html')


@app.get('/admin/dashboard', endpoint='dashboard')
@login_required
def dashboard():
    user = model.User.query.get(session.get('user_id'))
    return render_template('admin/dashboard.html', user=user)


# ===============================
# Error Handlers
# ===============================
# @app.errorhandler(404)
# def not_found(error):
#     return render_template('404.html'), 404  # Better to return a template than JSON for users
#
#
# @app.errorhandler(500)
# def server_error(error):
#     return {"error": "Server Error", "message": str(error)}, 500


if __name__ == "__main__":
    app.run(debug=True)