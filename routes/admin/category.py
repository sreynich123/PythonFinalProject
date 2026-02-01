from flask import render_template, request, redirect, url_for, flash
from app import app, db
from model import Category

# List all categories
@app.get('/admin/category')
def category():
    categories = Category.query.all()
    return render_template('admin/category/add.html', categories=categories)

# Category form (create/edit)
@app.get('/admin/category/form')
def category_form():
    status = request.args.get('status')
    category_id = request.args.get('category_id')
    category = None
    if status == 'edit' and category_id:
        category = Category.query.get_or_404(category_id)
    return render_template('admin/category/form_cat.html', status=status, category=category)

# Confirm delete page
@app.get('/admin/category/confirm_delete/<int:category_id>')
def category_confirm(category_id):
    category = Category.query.get_or_404(category_id)
    return render_template('admin/category/confirm_cat.html', category=category)

# Create or update category
@app.post('/admin/category/create')
def category_create():
    form = request.form
    status = form.get('status')
    category_id = form.get('category_id')
    name = form.get('name')

    if not name:
        flash("Category name is required", "danger")
        return redirect(request.referrer)

    if status == 'edit' and category_id:
        category = Category.query.get_or_404(category_id)
        category.name = name
    else:
        category = Category(name=name)
        db.session.add(category)

    db.session.commit()
    flash("Category saved successfully!", "success")
    return redirect(url_for('category'))

# Delete category
@app.post('/admin/category/delete/<int:category_id>')
def category_delete(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    flash("Category deleted successfully!", "success")
    return redirect(url_for('category'))
