"""
Database instance for the application
This file creates a SQLAlchemy instance that can be imported by models
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
