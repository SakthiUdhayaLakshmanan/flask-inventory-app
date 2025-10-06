# Inventory Management Flask App

This is a simple Inventory Management web application built with Flask and SQLite.
It allows you to create/edit/view Products, Locations, and Product Movements. It
also provides a report showing the balance quantity of each product in each location.

## Features
- Add/Edit/View Products
- Add/Edit/View Locations
- Add/Edit/View Product Movements (move into / out of / between locations)
- Balance report: grid view with Product | Warehouse | Qty
- Bootstrap-based responsive UI with clean forms

## Quick start
1. Make sure you have Python 3.10+ installed.
2. Create and activate a virtualenv (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate    # macOS/Linux
   venv\Scripts\activate     # Windows
   ```
3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize the database and load demo data:
   ```bash
   python init_db.py
   ```
5. Run the app:
   ```bash
   flask run
   ```
   or
   ```bash
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## Notes
- Database used: SQLite (file `inventory.db`).
- Primary keys are text (IDs are strings). The seed script generates simple IDs.
- The seed script creates 4 products, 4 locations and 20 product movements (sample).
- The `report` page shows quantities per product per location.

## Files of interest
- `app.py` - main Flask app
- `models.py` - database helpers and queries
- `templates/` - HTML templates (Bootstrap)
- `static/` - CSS
- `init_db.py` - initialize and seed the database
- `requirements.txt` - Python dependencies

Enjoy! — Sakthi-friendly sample app
