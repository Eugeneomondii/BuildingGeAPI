#!/usr/bin/env python3

from flask import Flask, make_response, jsonify
from flask_migrate import Migrate

from models import db, Bakery, BakedGood

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)

db.init_app(app)

with app.app_context():
    db.create_all()

    if not Bakery.query.first():
        bakery1 = Bakery(name='Downtown Bakery')
        bakery2 = Bakery(name='Uptown Bakery')
        db.session.add_all([bakery1, bakery2])
        db.session.commit()

        bg1 = BakedGood(name='Chocolate Cake', price=20, bakery_id=bakery1.id)
        bg2 = BakedGood(name='Blueberry Muffin', price=5, bakery_id=bakery1.id)
        bg3 = BakedGood(name='Croissant', price=3, bakery_id=bakery2.id)
        bg4 = BakedGood(name='Apple Pie', price=15, bakery_id=bakery2.id)
        db.session.add_all([bg1, bg2, bg3, bg4])
        db.session.commit()

@app.route('/')
def index():
    return '<h1>Bakery GET API</h1>'

@app.route('/bakeries')
def bakeries():
    bakeries = Bakery.query.all()
    return jsonify([
        {
            "id": b.id,
            "name": b.name,
            "created_at": b.created_at.isoformat(),
        }
        for b in bakeries
    ]), 200

@app.route('/bakeries/<int:id>')
def bakery_by_id(id):
    bakery = Bakery.query.get(id)
    return jsonify({
        "id": bakery.id,
        "name": bakery.name,
        "created_at": bakery.created_at.isoformat(),
        }), 200

@app.route('/baked_goods/by_price')
def baked_goods_by_price():
    baked_goods = (
        BakedGood.query
        .order_by(BakedGood.price.desc())
        .all()
    )

    return jsonify([
        {
            "id": bg.id,
            "name": bg.name,
            "price": bg.price,
            "created_at": bg.created_at.isoformat(),
        }
        for bg in baked_goods
    ]), 200

@app.route('/baked_goods/most_expensive')
def most_expensive_baked_good():
    bg = (
        BakedGood.query
        .order_by(BakedGood.price.desc())
        .first()
    )

    return jsonify({
        "id": bg.id,
        "name": bg.name,
        "price": bg.price,
        "created_at": bg.created_at.isoformat(),
    }), 200

if __name__ == '__main__':
    app.run(port=5555, debug=True)
