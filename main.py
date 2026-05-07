from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///vendor.db'
db = SQLAlchemy(app)

class Vendor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))
    price = db.Column(db.Float)

    vendor_id = db.Column(db.Integer)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer)
    product_id = db.Column(db.Integer)

def create_order(user_id, product_id):
    order = Order(
        user_id=user_id,
        product_id=product_id
    )

    db.session.add(order)
    db.session.commit()

with app.app_context():
    db.create_all()

    v1 = Vendor(name="Tech Store")

    p1 = Product(
        name="Keyboard",
        price=120,
        vendor_id=1
    )

    db.session.add_all([v1, p1])
    db.session.commit()

    create_order(1, 1)
