# admin_routes.py

from flask import render_template, session, flash, redirect, url_for
from app import app
from model import User

@app.get('/admin/dashboard')
def dashboard_view():  # <- single function for this URL
    if 'user_id' not in session:
        flash("Please login first", "warning")
        return redirect(url_for('admin_login'))

    user = User.query.get(session['user_id'])
    return render_template(
        'admin/dashboard/index.html',  # your template
        user=user,
        modules='dashboard'            # sidebar active highlighting
    )
