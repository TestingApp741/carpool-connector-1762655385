from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    vehicle_info = db.Column(db.String(255), nullable=True)
    preferences = db.Column(db.JSON, nullable=True)
    ride_requests = db.relationship('RideRequest', backref='user', lazy=True)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

class Ride(db.Model):
    __tablename__ = 'rides'
    
    id = db.Column(db.Integer, primary_key=True)
    driver_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    destination = db.Column(db.String(255), nullable=False)
    departure_time = db.Column(db.DateTime, nullable=False)
    available_seats = db.Column(db.Integer, nullable=False)
    ride_requests = db.relationship('RideRequest', backref='ride', lazy=True)

class RideRequest(db.Model):
    __tablename__ = 'ride_requests'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    ride_id = db.Column(db.Integer, db.ForeignKey('rides.id'), nullable=False)
    request_time = db.Column(db.DateTime, default=datetime.utcnow)

def init_db():
    if not os.path.exists('data'):
        os.makedirs('data')
    db.create_all()

def save_data_to_json(data: dict, filename: str) -> None:
    filepath = os.path.join('data', filename)
    with open(filepath, 'w') as json_file:
        json.dump(data, json_file, indent=4)

def load_data_from_json(filename: str) -> dict:
    filepath = os.path.join('data', filename)
    if not os.path.exists(filepath):
        return {}
    with open(filepath, 'r') as json_file:
        return json.load(json_file)