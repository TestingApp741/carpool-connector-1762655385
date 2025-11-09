import os
import json
import re
import logging
from typing import Dict, Any, Optional
from werkzeug.security import generate_password_hash, check_password_hash

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Constants
USER_DATA_FILE = 'data/users.json'

# Ensure the data directory exists
os.makedirs(os.path.dirname(USER_DATA_FILE), exist_ok=True)

def load_user_data() -> Dict[str, Any]:
    """Load user data from a JSON file."""
    if not os.path.exists(USER_DATA_FILE):
        return {}
    with open(USER_DATA_FILE, 'r') as file:
        return json.load(file)

def save_user_data(data: Dict[str, Any]) -> None:
    """Save user data to a JSON file."""
    with open(USER_DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def validate_email(email: str) -> bool:
    """Validate the email format."""
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    is_valid = re.match(email_regex, email) is not None
    logger.debug(f"Email validation for '{email}': {is_valid}")
    return is_valid

def validate_password(password: str) -> bool:
    """Validate the password strength."""
    is_valid = len(password) >= 8
    logger.debug(f"Password validation for '{password}': {is_valid}")
    return is_valid

def register_user(email: str, password: str) -> Optional[str]:
    """Register a new user with email and password."""
    if not validate_email(email):
        logger.error("Invalid email format.")
        return "Invalid email format."
    if not validate_password(password):
        logger.error("Password must be at least 8 characters long.")
        return "Password must be at least 8 characters long."

    users = load_user_data()
    if email in users:
        logger.error("User already exists.")
        return "User already exists."

    hashed_password = generate_password_hash(password)
    users[email] = {'password': hashed_password}
    save_user_data(users)
    logger.info(f"User registered: {email}")
    return None

def login_user(email: str, password: str) -> Optional[str]:
    """Authenticate a user with email and password."""
    users = load_user_data()
    user = users.get(email)

    if user is None:
        logger.error("User not found.")
        return "User not found."
    
    if not check_password_hash(user['password'], password):
        logger.error("Invalid password.")
        return "Invalid password."

    logger.info(f"User logged in: {email}")
    return None

def validate_user_data(email: str, password: str) -> Optional[str]:
    """Validate user input data for registration and login."""
    if not validate_email(email):
        return "Invalid email format."
    if not validate_password(password):
        return "Password must be at least 8 characters long."
    return None

def get_user(email: str) -> Optional[Dict[str, Any]]:
    """Retrieve user data by email."""
    users = load_user_data()
    return users.get(email)

def update_user(email: str, new_data: Dict[str, Any]) -> Optional[str]:
    """Update user data."""
    users = load_user_data()
    if email not in users:
        logger.error("User not found for update.")
        return "User not found."

    users[email].update(new_data)
    save_user_data(users)
    logger.info(f"User updated: {email}")
    return None

def delete_user(email: str) -> Optional[str]:
    """Delete a user by email."""
    users = load_user_data()
    if email not in users:
        logger.error("User not found for deletion.")
        return "User not found."

    del users[email]
    save_user_data(users)
    logger.info(f"User deleted: {email}")
    return None