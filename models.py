import sqlite3
from datetime import datetime
from collections import defaultdict

def get_db(path):
    conn = sqlite3.connect(path, detect_types=sqlite3.PARSE_DECLTYPES)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(path):
    db = get_db(path)
    cur = db.cursor()
    cur.executescript('''
    CREATE TABLE IF NOT EXISTS Product (
        product_id TEXT PRIMARY KEY,
        name TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS Location (
        location_id TEXT PRIMARY KEY,
        name TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS ProductMovement (
        movement_id TEXT PRIMARY KEY,
        timestamp TEXT,
        from_location TEXT,
        to_location TEXT,
        product_id TEXT,
        qty INTEGER,
        FOREIGN KEY(product_id) REFERENCES Product(product_id),
        FOREIGN KEY(from_location) REFERENCES Location(location_id),
        FOREIGN KEY(to_location) REFERENCES Location(location_id)
    );
    ''')
    db.commit()
    db.close()


class Product:
    @staticmethod
    def all(db):
        cur = db.cursor()
        cur.execute('SELECT * FROM Product ORDER BY name')
        return cur.fetchall()
    @staticmethod
    def get(db, product_id):
        cur = db.cursor()
        cur.execute('SELECT * FROM Product WHERE product_id=?', (product_id,))
        return cur.fetchone()
    @staticmethod
    def create(db, product_id, name):
        cur = db.cursor()
        cur.execute('INSERT OR REPLACE INTO Product (product_id,name) VALUES (?,?)', (product_id, name))
        db.commit()
    @staticmethod
    def update(db, product_id, name):
        cur = db.cursor()
        cur.execute('UPDATE Product SET name=? WHERE product_id=?', (name, product_id))
        db.commit()


class Location:
    @staticmethod
    def all(db):
        cur = db.cursor()
        cur.execute('SELECT * FROM Location ORDER BY name')
        return cur.fetchall()
    @staticmethod
    def get(db, location_id):
        cur = db.cursor()
        cur.execute('SELECT * FROM Location WHERE location_id=?', (location_id,))
        return cur.fetchone()
    @staticmethod
    def create(db, location_id, name):
        cur = db.cursor()
        cur.execute('INSERT OR REPLACE INTO Location (location_id,name) VALUES (?,?)', (location_id, name))
        db.commit()
    @staticmethod
    def update(db, location_id, name):
        cur = db.cursor()
        cur.execute('UPDATE Location SET name=? WHERE location_id=?', (name, location_id))
        db.commit()


class ProductMovement:
    @staticmethod
    def all(db):
        cur = db.cursor()
        cur.execute('SELECT pm.*, p.name as product_name, f.name as from_name, t.name as to_name FROM ProductMovement pm LEFT JOIN Product p ON pm.product_id=p.product_id LEFT JOIN Location f ON pm.from_location=f.location_id LEFT JOIN Location t ON pm.to_location=t.location_id ORDER BY timestamp DESC')
        return cur.fetchall()
    @staticmethod
    def get(db, movement_id):
        cur = db.cursor()
        cur.execute('SELECT * FROM ProductMovement WHERE movement_id=?', (movement_id,))
        return cur.fetchone()
    @staticmethod
    def create(db, movement_id, product_id, qty, from_location, to_location):
        cur = db.cursor()
        ts = datetime.utcnow().isoformat()
        cur.execute('INSERT OR REPLACE INTO ProductMovement (movement_id,timestamp,from_location,to_location,product_id,qty) VALUES (?,?,?,?,?,?)',
                    (movement_id, ts, from_location, to_location, product_id, qty))
        db.commit()
    @staticmethod
    def update(db, movement_id, qty, from_location, to_location):
        cur = db.cursor()
        cur.execute('UPDATE ProductMovement SET qty=?, from_location=?, to_location=? WHERE movement_id=?',
                    (qty, from_location, to_location, movement_id))
        db.commit()


def get_balances(db):
    cur = db.cursor()
    cur.execute('SELECT product_id FROM Product')
    products = [r['product_id'] for r in cur.fetchall()]
    cur.execute('SELECT location_id FROM Location')
    locations = [r['location_id'] for r in cur.fetchall()]
    
    cur.execute('SELECT * FROM ProductMovement ORDER BY timestamp ASC')
    balances = defaultdict(lambda: defaultdict(int))  
    for m in cur.fetchall():
        pid = m['product_id']
        qty = m['qty'] or 0
        f = m['from_location']
        t = m['to_location']
        if f:
            balances[pid][f] -= qty
        if t:
            balances[pid][t] += qty
    rows = []
    
    for pid in products:
        for loc in locations:
            q = balances[pid].get(loc, 0)
            if q != 0:
                rows.append({'product_id': pid, 'location_id': loc, 'qty': q})
    
    for r in rows:
        cur.execute('SELECT name FROM Product WHERE product_id=?', (r['product_id'],))
        r['product_name'] = cur.fetchone()['name']
        cur.execute('SELECT name FROM Location WHERE location_id=?', (r['location_id'],))
        r['location_name'] = cur.fetchone()['name']
    return rows
