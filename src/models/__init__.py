from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import models after db initialization
from .state_advanced import StateAdvanced

