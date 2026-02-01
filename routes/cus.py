from flask import Flask, render_template, request, redirect, url_for, flash, session
import json

app = Flask(__name__)
app.secret_key = "your_secret_key"

# ===== Simulated Databases =====
users = {}    # key=email, value=dict(name, password)
orders = []   # list of orders

# ===== HOME / DASHBOARD =====
@app.route('/')
def home():
    if 'customer_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('customer_login'))

@app.route('/dashboard')
def dashboard():
    if 'customer_id' not in session:
        flash("Please login first", "warning")
        return redirect(url_for('customer_login'))
    return render_template('admin/dashboard.html', user=session['customer_name'], orders=orders)

# ===== REGISTER =====
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for('register'))

        if email in users:
            flash("Email already registered", "danger")
            return redirect(url_for('register'))

        users[email] = {"name": fullname, "password": password}
        flash("Registration successful! Please login.", "success")
        return redirect(url_for('customer_login'))

    return render_template('register.html')

# ===== LOGIN =====
@app.route('/login', methods=['GET', 'POST'])
def customer_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        customer = users.get(email)
        if not customer or customer['password'] != password:
            flash("Invalid email or password", "danger")
            return redirect(url_for('customer_login'))

        # Save user info in session
        session['customer_id'] = email
        session['customer_name'] = customer['name']
        session['customer_email'] = email

        flash("Login successful!", "success")

        # Redirect back to checkout if that was the next page
        next_page = request.args.get('next')
        return redirect(next_page or url_for('dashboard'))

    return render_template('user/login.html', next=request.args.get('next'))

# ===== LOGOUT =====
@app.route('/logout')
def customer_logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect(url_for('customer_login'))

# ===== CHECKOUT =====

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if 'customer_id' not in session:
        flash("Please login before checkout", "warning")
        return redirect(url_for('customer_login', next=url_for('checkout')))

    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        phone = request.form['phone']
        address = request.form['address']
        cart_items = json.loads(request.form.get('cart_item', '[]'))

        if not cart_items:
            flash("Your cart is empty", "danger")
            return redirect(url_for('checkout'))

        orders.append({
            "customer": full_name,
            "email": email,
            "phone": phone,
            "address": address,
            "items": cart_items
        })

        session.update({
            'customer_name': full_name,
            'customer_email': email,
            'customer_phone': phone,
            'customer_address': address
        })

        flash("Your order has been placed successfully!", "success")
        return redirect(url_for('dashboard'))

    return render_template(
        'checkout.html',
        full_name=session.get('customer_name', ''),
        email=session.get('customer_email', ''),
        phone=session.get('customer_phone', ''),
        address=session.get('customer_address', '')
    )


# ===== RUN APP =====
if __name__ == '__main__':
    app.run(debug=True)
