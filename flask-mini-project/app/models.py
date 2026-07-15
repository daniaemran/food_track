from app import db


class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(200),
        nullable=False
    )


class Food(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    dish_name = db.Column(
        db.String(100),
        nullable=False
    )

    price = db.Column(
        db.Float,
        nullable=False
    )

    rating = db.Column(
        db.Float,
        nullable=False
    )

    spice_level = db.Column(
        db.String(50),
        nullable=False
    )

    location = db.Column(
        db.String(100),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )