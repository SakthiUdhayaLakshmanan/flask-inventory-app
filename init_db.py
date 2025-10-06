import os, random
from models import init_db, get_db, Product, Location, ProductMovement

DB_PATH = os.path.join(os.path.dirname(__file__), 'inventory.db')

def seed(db):
    
    products = [
        ('P-A', 'Product A'),
        ('P-B', 'Product B'),
        ('P-C', 'Product C'),
        ('P-D', 'Product D'),
    ]
    for pid, name in products:
        Product.create(db, pid, name)
    
    locations = [
        ('L-1', 'Warehouse Alpha'),
        ('L-2', 'Warehouse Beta'),
        ('L-3', 'Showroom'),
        ('L-4', 'Transit'),
    ]
    for lid, name in locations:
        Location.create(db, lid, name)
    
    mids = 1
    movements = []
    
    movements += [('M%03d' % i, 'P-A', 10, None, 'L-1') for i in range(1,4)]
    movements += [('M%03d' % i, 'P-B', 7, None, 'L-1') for i in range(4,7)]
    movements += [('M%03d' % i, 'P-A', 5, None, 'L-2') for i in range(7,9)]
    movements += [('M%03d' % i, 'P-C', 12, None, 'L-3') for i in range(9,12)]
   
    movements += [('M%03d' % i, 'P-A', 4, 'L-1', 'L-2') for i in range(12,15)]
    movements += [('M%03d' % i, 'P-B', 2, 'L-1', 'L-3') for i in range(15,17)]
    movements += [('M%03d' % i, 'P-D', 8, None, 'L-4') for i in range(17,19)]
    movements += [('M%03d' % i, 'P-D', 3, 'L-4', 'L-1') for i in range(19,21)]
    for mid, pid, qty, f, t in movements:
        ProductMovement.create(db, mid, pid, qty, f, t)

if __name__ == '__main__':
    if os.path.exists(DB_PATH):
        print('Removing existing DB:', DB_PATH)
        os.remove(DB_PATH)
    init_db(DB_PATH)
    db = get_db(DB_PATH)
    seed(db)
    db.close()
    print('Initialized and seeded database at', DB_PATH)
