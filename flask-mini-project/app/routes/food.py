from flask import (
    Blueprint,
    render_template,
    request,
    jsonify,
    session
)

from app import db
from app.models import Food

food_bp = Blueprint(
    'food',
    __name__
)


# ==========================
# DASHBOARD PAGE
# ==========================

@food_bp.route('/dashboard')
def dashboard():

    if 'user_id' not in session:

        return jsonify({
            "message": "Please login first"
        }), 401

    return render_template(
        'dashboard.html'
    )


# ==========================
# VIEW FOODS PAGE
# ==========================

@food_bp.route('/foods-page')
def foods_page():

    if 'user_id' not in session:

        return jsonify({
            "message": "Please login first"
        }), 401

    return render_template(
        'view_foods.html'
    )


# ==========================
# DASHBOARD DATA API
# ==========================

@food_bp.route('/dashboard-data')
def dashboard_data():

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    foods = Food.query.filter_by(
        user_id=session['user_id']
    ).all()

    total_dishes = len(foods)

    total_spent = sum(
        food.price for food in foods
    )

    most_visited_location = "No Data"

    if foods:

        location_count = {}

        for food in foods:

            location_count[food.location] = (
                location_count.get(
                    food.location,
                    0
                ) + 1
            )

        most_visited_location = max(
            location_count,
            key=location_count.get
        )

    top_dishes = sorted(
        foods,
        key=lambda food: food.rating,
        reverse=True
    )[:5]

    return jsonify({

        "total_dishes":
        total_dishes,

        "total_spent":
        total_spent,

        "most_visited_location":
        most_visited_location,

        "top_dishes": [

            {
                "dish_name":
                food.dish_name,

                "location":
                food.location,

                "rating":
                food.rating

            }

            for food in top_dishes

        ]

    })


# ==========================
# CREATE FOOD
# ==========================

@food_bp.route(
    '/foods',
    methods=['POST']
)
def create_food():

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    data = request.get_json()

    new_food = Food(

        dish_name=
        data['dish_name'],

        price=
        data['price'],

        rating=
        data['rating'],

        spice_level=
        data['spice_level'],

        location=
        data['location'],

        user_id=
        session['user_id']

    )

    db.session.add(
        new_food
    )

    db.session.commit()

    return jsonify({

        "message":
        "Food added successfully"

    }), 201


# ==========================
# READ ALL FOODS
# ==========================

@food_bp.route('/foods')
def get_foods():

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    foods = Food.query.filter_by(
        user_id=session['user_id']
    ).all()

    return jsonify([

        {

            "id":
            food.id,

            "dish_name":
            food.dish_name,

            "price":
            food.price,

            "rating":
            food.rating,

            "spice_level":
            food.spice_level,

            "location":
            food.location

        }

        for food in foods

    ])


# ==========================
# READ ONE FOOD
# ==========================

@food_bp.route('/foods/<int:id>')
def get_food(id):

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    food = Food.query.get(id)

    if not food:

        return jsonify({
            "message": "Food not found"
        }), 404

    return jsonify({

        "id":
        food.id,

        "dish_name":
        food.dish_name,

        "price":
        food.price,

        "rating":
        food.rating,

        "spice_level":
        food.spice_level,

        "location":
        food.location

    })


# ==========================
# UPDATE FOOD
# ==========================

@food_bp.route(
    '/foods/<int:id>',
    methods=['PUT']
)
def update_food(id):

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    food = Food.query.get(id)

    if not food:

        return jsonify({
            "message": "Food not found"
        }), 404

    data = request.get_json()

    food.dish_name = data['dish_name']
    food.price = data['price']
    food.rating = data['rating']
    food.spice_level = data['spice_level']
    food.location = data['location']

    db.session.commit()

    return jsonify({

        "message":
        "Food updated successfully"

    })


# ==========================
# DELETE FOOD
# ==========================

@food_bp.route(
    '/foods/<int:id>',
    methods=['DELETE']
)
def delete_food(id):

    if 'user_id' not in session:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    food = Food.query.get(id)

    if not food:

        return jsonify({
            "message": "Food not found"
        }), 404

    db.session.delete(food)

    db.session.commit()

    return jsonify({

        "message":
        "Food deleted successfully"

    })