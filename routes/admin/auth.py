from flask import render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from app import app, db
from model import User

# --- Admin Login Page ---
@app.get('/admin/login')
def login():
    # If already logged in, redirect to dashboard
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('admin/login.html')


# --- Admin Login Handler ---
@app.post('/admin/do_login')
def admin_do_login():
    email = request.form.get('email')
    password = request.form.get('password')

    if not email or not password:
        flash("Please enter both email and password", "danger")
        return redirect(url_for('admin_login'))

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password, password):
        flash("Invalid email or password", "danger")
        return redirect(url_for('admin_login'))

    # Save user info in session
    session['user_id'] = user.id
    session['username'] = user.username
    flash(f"Welcome, {user.username}!", "success")
    return redirect(url_for('dashboard'))


# --- Admin Logout ---
@app.get('/admin/logout')
def logout_user():  # endpoint is 'logout_user'
    session.clear()
    flash("Logged out successfully", "success")
    return redirect(url_for('admin_login'))