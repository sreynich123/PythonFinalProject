# from flask import render_template, request, redirect, url_for
# from werkzeug.security import generate_password_hash
# from werkzeug.utils import secure_filename
# import os
# from app import app, db
# from model import User
# import uuid
#
# UPLOAD_FOLDER = 'static/uploads'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
#
# @app.get('/admin/user')
# def user():
#     users = User.query.all()
#     return render_template('admin/user/index.html', users=users)
#
# @app.get('/admin/user/form')
# def user_form():
#     status = request.args.get('status')
#     user_id = request.args.get('user_id')
#     user = None
#     if status == 'edit' and user_id:
#         user = User.query.get(user_id)
#     return render_template('admin/user/form.html', status=status, user=user)
#
# @app.get('/admin/user/confirm')
# def user_confirm():
#     user_id = request.args.get('user_id', type=int)
#     if not user_id:
#         return redirect(url_for('user'))
#     user = User.query.get_or_404(user_id)
#     return render_template('admin/user/confirm.html', user=user)
#
# @app.post('/admin/user/create')
# def user_create():
#     form = request.form
#     files = request.files
#     status = form.get('status')
#     user_id = form.get('user_id')
#
#     photo_file = files.get('photo')
#     photo_filename = None
#     if photo_file and photo_file.filename != '':
#         if not allowed_file(photo_file.filename):
#             return "Invalid image type", 400
#         os.makedirs(UPLOAD_FOLDER, exist_ok=True)
#         ext = photo_file.filename.rsplit('.', 1)[1].lower()
#         filename = f"{uuid.uuid4().hex}.{ext}"
#         photo_file.save(os.path.join(UPLOAD_FOLDER, filename))
#         photo_filename = filename
#
#     if status == 'edit' and user_id:
#         user = User.query.get_or_404(user_id)
#         if photo_filename and user.photo:
#             old_path = os.path.join(UPLOAD_FOLDER, user.photo)
#             if os.path.exists(old_path):
#                 os.remove(old_path)
#         user.username = form.get('username')
#         user.email = form.get('email')
#         password = form.get('password')
#         if password:
#             user.password = generate_password_hash(password)
#         if photo_filename:
#             user.photo = photo_filename
#     else:
#         user = User(
#             username=form.get('username'),
#             email=form.get('email'),
#             password=generate_password_hash(form.get('password')),
#             photo=photo_filename
#         )
#         db.session.add(user)
#
#     db.session.commit()
#     return redirect(url_for('user'))

from flask import render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from werkzeug.utils import secure_filename
import os
import uuid

from app import app, db
from model import User, Brand

# Upload config
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # Optional: limit upload size to 2MB

# Helper function to check allowed file extensions
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# List all users
@app.get('/admin/user')
def user():
    users = User.query.all()
    return render_template('admin/user/index.html', users=users)

# User form (create/edit)
@app.get('/admin/user/form')
def user_form():
    status = request.args.get('status')
    user_id = request.args.get('user_id')
    user = None
    if status == 'edit' and user_id:
        user = User.query.get_or_404(user_id)
    return render_template('admin/user/form.html', status=status, user=user)

# Confirm page
@app.route('/admin/user/confirm_delete/<int:user_id>')
def user_confirm(user_id):
    user = User.query.get_or_404(user_id)
    brand = Brand.query.get(user.brand_id) if user.brand_id else None
    return render_template('admin/user/confirm.html', user=user, brand=brand)


# Create or update user
@app.post('/admin/user/create')
def user_create():
    form = request.form
    files = request.files
    status = form.get('status')
    user_id = form.get('user_id')

    # Handle file upload
    photo_file = files.get('photo')
    photo_filename = None
    if photo_file and photo_file.filename != '':
        if not allowed_file(photo_file.filename):
            flash("Invalid image type. Allowed types: png, jpg, jpeg, gif.", "danger")
            return redirect(request.referrer)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        ext = photo_file.filename.rsplit('.', 1)[1].lower()
        filename = f"{uuid.uuid4().hex}.{ext}"
        photo_file.save(os.path.join(UPLOAD_FOLDER, filename))
        photo_filename = filename

    # Edit existing user
    if status == 'edit' and user_id:
        user = User.query.get_or_404(user_id)
        if photo_filename and user.photo:
            old_path = os.path.join(UPLOAD_FOLDER, user.photo)
            if os.path.exists(old_path):
                os.remove(old_path)
        user.username = form.get('username')
        user.email = form.get('email')
        password = form.get('password')
        if password:
            user.password = generate_password_hash(password)
        if photo_filename:
            user.photo = photo_filename

    # Create new user
    else:
        password = form.get('password')
        if not password:
            flash("Password is required for new users.", "danger")
            return redirect(request.referrer)

        user = User(
            brand_id=1,
            username=form.get('username'),
            email=form.get('email'),
            password=generate_password_hash(password),
            photo=photo_filename
        )
        db.session.add(user)

    db.session.commit()
    flash("User saved successfully!", "success")
    return redirect(url_for('user'))


@app.post('/admin/user/delete/<int:user_id>')
def user_delete(user_id):
    user = User.query.get_or_404(user_id)

    # 1. Clean up the photo file from your storage if it exists
    if user.photo:
        photo_path = os.path.join(app.config['UPLOAD_FOLDER'], user.photo)
        if os.path.exists(photo_path):
            os.remove(photo_path)

    # 2. Delete from database
    db.session.delete(user)
    db.session.commit()

    flash("User has been deleted successfully.", "success")
    return redirect(url_for('user'))
