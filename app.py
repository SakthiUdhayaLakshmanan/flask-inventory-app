from flask import Flask, render_template, request, redirect, url_for, flash
from models import init_db, get_db, Product, Location, ProductMovement, get_balances
import os

app = Flask(__name__)
app.secret_key = 'dev-secret-key'  
DB_PATH = os.path.join(os.path.dirname(__file__), 'inventory.db')

@app.before_first_request
def setup():
    if not os.path.exists(DB_PATH):
        init_db(DB_PATH)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/products')
def products():
    db = get_db(DB_PATH)
    items = Product.all(db)
    return render_template('products/list.html', products=items)

@app.route('/products/add', methods=['GET','POST'])
def add_product():
    db = get_db(DB_PATH)
    if request.method == 'POST':
        pid = request.form['product_id'].strip()
        name = request.form['name'].strip()
        Product.create(db, pid, name)
        flash('Product added.')
        return redirect(url_for('products'))
    return render_template('products/form.html', product=None)

@app.route('/products/edit/<product_id>', methods=['GET','POST'])
def edit_product(product_id):
    db = get_db(DB_PATH)
    p = Product.get(db, product_id)
    if not p:
        flash('Product not found.')
        return redirect(url_for('products'))
    if request.method == 'POST':
        name = request.form['name'].strip()
        Product.update(db, product_id, name)
        flash('Product updated.')
        return redirect(url_for('products'))
    return render_template('products/form.html', product=p)


@app.route('/locations')
def locations():
    db = get_db(DB_PATH)
    items = Location.all(db)
    return render_template('locations/list.html', locations=items)

@app.route('/locations/add', methods=['GET','POST'])
def add_location():
    db = get_db(DB_PATH)
    if request.method == 'POST':
        lid = request.form['location_id'].strip()
        name = request.form['name'].strip()
        Location.create(db, lid, name)
        flash('Location added.')
        return redirect(url_for('locations'))
    return render_template('locations/form.html', location=None)

@app.route('/locations/edit/<location_id>', methods=['GET','POST'])
def edit_location(location_id):
    db = get_db(DB_PATH)
    l = Location.get(db, location_id)
    if not l:
        flash('Location not found.')
        return redirect(url_for('locations'))
    if request.method == 'POST':
        name = request.form['name'].strip()
        Location.update(db, location_id, name)
        flash('Location updated.')
        return redirect(url_for('locations'))
    return render_template('locations/form.html', location=l)


@app.route('/movements')
def movements():
    db = get_db(DB_PATH)
    items = ProductMovement.all(db)
    products = Product.all(db)
    locations = Location.all(db)
    return render_template('movements/list.html', movements=items, products=products, locations=locations)

@app.route('/movements/add', methods=['GET','POST'])
def add_movement():
    db = get_db(DB_PATH)
    products = Product.all(db)
    locations = Location.all(db)
    if request.method == 'POST':
        mid = request.form['movement_id'].strip()
        product_id = request.form['product_id']
        qty = int(request.form['qty'])
        from_loc = request.form['from_location'] or None
        to_loc = request.form['to_location'] or None
        ProductMovement.create(db, mid, product_id, qty, from_loc, to_loc)
        flash('Movement recorded.')
        return redirect(url_for('movements'))
    return render_template('movements/form.html', products=products, locations=locations, movement=None)

@app.route('/movements/edit/<movement_id>', methods=['GET','POST'])
def edit_movement(movement_id):
    db = get_db(DB_PATH)
    m = ProductMovement.get(db, movement_id)
    if not m:
        flash('Movement not found.')
        return redirect(url_for('movements'))
    products = Product.all(db)
    locations = Location.all(db)
    if request.method == 'POST':
        qty = int(request.form['qty'])
        from_loc = request.form['from_location'] or None
        to_loc = request.form['to_location'] or None
        ProductMovement.update(db, movement_id, qty, from_loc, to_loc)
        flash('Movement updated.')
        return redirect(url_for('movements'))
    return render_template('movements/form.html', products=products, locations=locations, movement=m)


@app.route('/report')
def report():
    db = get_db(DB_PATH)
    rows = get_balances(db)
    return render_template('report.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)
