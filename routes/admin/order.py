from flask import render_template, request, redirect, url_for, flash
from datetime import datetime

from app import app, db
from model import order, User, Customer, Order


# List all orders
@app.get('/admin/order')
def order_list():
    # We import the Class 'Order' from the 'order' module
    from model.order import Order

    # Use Order (Capital O) to query
    orders = Order.query.order_by(Order.date_time.desc()).all()
    return render_template('admin/order/order.html', orders=orders)

# 2. Perform the deletion
@app.route('/admin/orders/delete/<int:order_id>', methods=['POST'])
def delete_order(order_id):
    order = Order.query.get(order_id)
    if not order:
        flash(f"Order #{order_id} not found.", "warning")
        return redirect(url_for('order_list'))
    db.session.delete(order)
    db.session.commit()
    flash(f"Order #{order_id} has been deleted.", "success")
    return redirect(url_for('order_list'))

# # Confirm deletion page
# @app.get('/admin/order/confirm_delete/<int:order_id>')
# def order_confirm(order_id):
#     Order = order.query.get_or_404(order_id)
#     return render_template('admin/order/confirm.html', order=order)
#
# # Create or update order
# @app.post('/admin/order/create')
# def order_create():
#     form = request.form
#     status = form.get('status')
#     order_id = form.get('order_id')
#
#     user_id = form.get('user_id')
#     customer_id = form.get('customer_id')
#     order_status = int(form.get('status_code', 0))  # Optional: status code 0=Pending, 1=Completed, etc.
#
#     # Edit existing order
#     if status == 'edit' and order_id:
#         order = Order.query.get_or_404(order_id)
#         order.user_id = user_id
#         order.customer_id = customer_id
#         order.status = order_status
#
#     # Create new order
#     else:
#         order = Order(
#             user_id=user_id,
#             customer_id=customer_id,
#             status=order_status,
#             date_time=datetime.utcnow()
#         )
#         db.session.add(order)
#
#     db.session.commit()
#     flash("Order saved successfully!", "success")
#     return redirect(url_for('order_list'))
#
# # Delete order
# @app.post('/admin/order/delete/<int:order_id>')
# def order_delete(order_id):
#     order = Order.query.get_or_404(order_id)
#
#     # Optional: Delete associated order items if needed
#     # for item in order.items:
#     #     db.session.delete(item)
#
#     db.session.delete(order)
#     db.session.commit()
#
#     flash("Order has been deleted successfully.", "success")
#     return redirect(url_for('order_list'))
