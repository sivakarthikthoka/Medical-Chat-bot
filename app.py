from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Users Table
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    email = db.Column(db.String(100), unique=True)

    password = db.Column(db.String(100))


# Medicines Table
class Medicine(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    price = db.Column(db.Integer)

    stock = db.Column(db.Integer)


# Orders Table
class Order(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    medicine_name = db.Column(db.String(100))

    quantity = db.Column(db.Integer)

    total_price = db.Column(db.Integer)


# Create Database
with app.app_context():
    db.create_all()

print("Database Created Successfully")

if __name__ == "__main__":
    app.run(debug=True)