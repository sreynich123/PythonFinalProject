from flask import render_template, request, redirect, url_for, flash
import os, uuid

from werkzeug.utils import secure_filename

from app import app, db
from model import Product

UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.get('/admin/product')
def product_list():
    products = Product.query.all()
    return render_template(
        'admin/products/add_pr.html',
        products=products,
        modules='products'
    )

# -----------------------------
# PRODUCT FORM (Add / Edit)
# -----------------------------
@app.get('/admin/product/form')
def product_form():
    status = request.args.get('status')   # 'add' or 'edit'
    product_id = request.args.get('product_id')
    product = Product.query.get(product_id) if product_id else None
    return render_template(
        'admin/products/form_pr.html',
        status=status,
        product=product,
        modules='products'
    )

# -----------------------------
# CONFIRM DELETE
# -----------------------------
@app.get('/admin/product/confirm/<int:product_id>')
def product_confirm(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template(
        'admin/products/confirm_pr.html',
        product=product,
        modules='products'
    )

# -----------------------------
# CREATE / UPDATE PRODUCT
# -----------------------------
@app.post('/admin/product/create')
def product_create():
    form = request.form
    # receive the image file object
    uploaded_file = request.files.get('image')

    # Define these variables early so they are not "red" later
    status = form.get('status')
    p_id = form.get('product_id')  # Changed variable name to p_id to be safe
    final_image_name = None

    if uploaded_file and uploaded_file.filename:
        if not allowed_file(uploaded_file.filename):
            flash("Invalid image type", "danger")
            return redirect(request.referrer)

        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

        # 1. Get the extension (e.g., 'jpg')
        ext = uploaded_file.filename.rsplit('.', 1)[1].lower()

        # 2. Create name from product name
        name_for_file = secure_filename(form.get('name', 'product')).lower()
        final_image_name = f"{name_for_file}.{ext}"

        # 3. Save the actual file
        uploaded_file.save(os.path.join(UPLOAD_FOLDER, final_image_name))

    # --- Saving to Database ---
    if status == 'edit' and p_id:
        # Use p_id here to match the variable defined above
        product = Product.query.get_or_404(p_id)
        product.name = form.get('name')
        product.category = form.get('category')
        product.cost = form.get('cost')
        product.price = form.get('price')
        product.stock = form.get('stock')
        product.description = form.get('description')

        if final_image_name:
            product.image = final_image_name
    else:
        # Create a new product entry
        product = Product(
            name=form.get('name'),
            category=form.get('category'),
            cost=form.get('cost'),
            price=form.get('price'),
            stock=form.get('stock'),
            description=form.get('description'),
            image=final_image_name
        )
        db.session.add(product)

    db.session.commit()
    flash("Product saved successfully", "success")
    return redirect(url_for('product_list'))
# -----------------------------
# DELETE PRODUCT
# -----------------------------
@app.post('/admin/product/delete/<int:product_id>')
def product_delete(product_id):
    product = Product.query.get_or_404(product_id)

    if product.image:
        path = os.path.join(app.config['UPLOAD_FOLDER'], product.image)
        if os.path.exists(path):
            os.remove(path)

    db.session.delete(product)
    db.session.commit()
    flash("Product deleted", "success")
    return redirect(url_for('product_list'))