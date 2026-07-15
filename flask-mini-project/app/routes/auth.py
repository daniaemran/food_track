from flask import (
    Blueprint,
    render_template,
    request,
    jsonify,
    session
)

from app import db
from app.models import User

auth_bp = Blueprint(
    'auth',
    __name__
)


# ==========================
# LOGIN PAGE
# ==========================

@auth_bp.route('/login')
def login_page():

    return render_template(
        'login.html'
    )


# ==========================
# SIGNUP PAGE
# ==========================

@auth_bp.route('/signup')
def signup_page():

    return render_template(
        'signup.html'
    )


# ==========================
# SIGNUP API
# ==========================

@auth_bp.route(
    '/signup',
    methods=['POST']
)
def signup():

    data = request.get_json()

    username = data.get(
        'username'
    )

    password = data.get(
        'password'
    )

    existing_user = User.query.filter_by(
        username=username
    ).first()

    if existing_user:

        return jsonify({

            "success": False,

            "message":
            "Username already exists"

        }), 400

    new_user = User(

        username=username,

        password=password

    )

    db.session.add(
        new_user
    )

    db.session.commit()

    return jsonify({

        "success": True,

        "message":
        "Account created successfully"

    }), 201


# ==========================
# LOGIN API
# ==========================

@auth_bp.route(
    '/login',
    methods=['POST']
)
def login():

    data = request.get_json()

    username = data.get(
        'username'
    )

    password = data.get(
        'password'
    )

    user = User.query.filter_by(
        username=username
    ).first()

    if not user:

        return jsonify({

            "success": False,

            "message":
            "User not found"

        }), 404

    if user.password != password:

        return jsonify({

            "success": False,

            "message":
            "Incorrect password"

        }), 401

    session['user_id'] = user.id

    session['username'] = user.username

    return jsonify({

        "success": True,

        "message":
        "Login successful"

    })


# ==========================
# LOGOUT
# ==========================

@auth_bp.route('/logout')
def logout():

    session.clear()

    return jsonify({

        "success": True,

        "message":
        "Logged out successfully"

    })


# ==========================
# CHECK LOGIN STATUS
# ==========================

@auth_bp.route('/check-session')
def check_session():

    if 'user_id' in session:

        return jsonify({

            "logged_in": True,

            "username":
            session.get('username')

        })

    return jsonify({

        "logged_in": False

    })