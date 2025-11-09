from flask import Blueprint, request, jsonify
from models import User, RideRequest, db
from sqlalchemy.exc import IntegrityError
import logging

routes = Blueprint('routes', __name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@routes.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()
    try:
        new_user = User(
            email=data['email'],
            password=data['password'],
            name=data['name'],
            preferences=data.get('preferences', {})
        )
        db.session.add(new_user)
        db.session.commit()
        logger.info(f"User registered: {new_user.email}")
        return jsonify({"message": "User registered successfully"}), 201
    except IntegrityError:
        db.session.rollback()
        logger.error("User registration failed: Email already exists")
        return jsonify({"error": "Email already exists"}), 400
    except Exception as e:
        logger.error(f"Error during user registration: {str(e)}")
        return jsonify({"error": "Registration failed"}), 500

@routes.route('/rides', methods=['POST'])
def create_ride():
    data = request.get_json()
    try:
        new_ride = RideRequest(
            driver_id=data['driver_id'],
            destination=data['destination'],
            available_seats=data['available_seats'],
            departure_time=data['departure_time']
        )
        db.session.add(new_ride)
        db.session.commit()
        logger.info(f"Ride created by driver ID: {new_ride.driver_id}")
        return jsonify({"message": "Ride created successfully"}), 201
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error creating ride: {str(e)}")
        return jsonify({"error": "Ride creation failed"}), 500

@routes.route('/rides/search', methods=['GET'])
def search_rides():
    destination = request.args.get('destination')
    try:
        rides = RideRequest.query.filter_by(destination=destination).all()
        ride_list = [{"id": ride.id, "driver_id": ride.driver_id, "available_seats": ride.available_seats} for ride in rides]
        logger.info(f"Rides searched for destination: {destination}")
        return jsonify(ride_list), 200
    except Exception as e:
        logger.error(f"Error searching rides: {str(e)}")
        return jsonify({"error": "Search failed"}), 500

@routes.route('/rides/book/<int:ride_id>', methods=['POST'])
def book_ride(ride_id):
    data = request.get_json()
    try:
        ride = RideRequest.query.get(ride_id)
        if not ride:
            logger.warning(f"Ride ID {ride_id} not found")
            return jsonify({"error": "Ride not found"}), 404
        
        if ride.available_seats <= 0:
            logger.warning(f"No available seats for ride ID {ride_id}")
            return jsonify({"error": "No available seats"}), 400
        
        ride.available_seats -= 1
        db.session.commit()
        logger.info(f"Ride ID {ride_id} booked successfully")
        return jsonify({"message": "Ride booked successfully"}), 200
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error booking ride: {str(e)}")
        return jsonify({"error": "Booking failed"}), 500

@routes.route('/rides/<int:ride_id>', methods=['DELETE'])
def delete_ride(ride_id):
    try:
        ride = RideRequest.query.get(ride_id)
        if not ride:
            logger.warning(f"Ride ID {ride_id} not found for deletion")
            return jsonify({"error": "Ride not found"}), 404
        
        db.session.delete(ride)
        db.session.commit()
        logger.info(f"Ride ID {ride_id} deleted successfully")
        return jsonify({"message": "Ride deleted successfully"}), 200
    except Exception as e:
        db.session.rollback()
        logger.error(f"Error deleting ride: {str(e)}")
        return jsonify({"error": "Deletion failed"}), 500

def register_routes(app):
    app.register_blueprint(routes)