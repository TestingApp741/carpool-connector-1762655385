import os
import json
import logging
from typing import Any, Dict

class Config:
    """Base configuration class."""
    SECRET_KEY: str = os.environ.get('SECRET_KEY', 'default_secret_key')
    DEBUG: bool = os.environ.get('DEBUG', 'False').lower() in ('true', '1', 't')
    DATABASE_URI: str = os.environ.get('DATABASE_URI', 'sqlite:///app.db')
    LOGGING_LEVEL: str = os.environ.get('LOGGING_LEVEL', 'INFO')

    @staticmethod
    def init_app(app: Any) -> None:
        """Initialize app with configuration."""
        app.config.from_object(Config)
        Config.setup_logging()

    @staticmethod
    def setup_logging() -> None:
        """Set up logging configuration."""
        logging.basicConfig(level=Config.LOGGING_LEVEL,
                            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def load_config_from_file(file_path: str) -> Dict[str, Any]:
    """Load configuration from a JSON file."""
    if not os.path.exists(file_path):
        logging.warning(f"Configuration file {file_path} not found. Using default settings.")
        return {}

    with open(file_path, 'r') as config_file:
        try:
            config_data = json.load(config_file)
            return config_data
        except json.JSONDecodeError as e:
            logging.error(f"Error decoding JSON from {file_path}: {e}")
            return {}

def create_app() -> Any:
    """Create and configure the Flask app."""
    from flask import Flask
    app = Flask(__name__)

    # Load configuration from environment variables and JSON file
    config_file_path = os.path.join(os.path.dirname(__file__), 'config.json')
    file_config = load_config_from_file(config_file_path)

    # Update app config with file settings if available
    for key, value in file_config.items():
        app.config[key] = value

    Config.init_app(app)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))