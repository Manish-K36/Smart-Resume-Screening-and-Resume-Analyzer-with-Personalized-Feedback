"""
Main Flask Application for Smart Resume Screening System
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import os

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resumescreening.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed extensions for file upload
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}
app.config['ALLOWED_EXTENSIONS'] = ALLOWED_EXTENSIONS

# Create upload folder if not exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Import and initialize db
from db import db
db.init_app(app)

# Import blueprints
from routes.main_routes import main_bp
from routes.recruiter_routes import recruiter_bp
from routes.jobseeker_routes import jobseeker_bp

# Register blueprints
app.register_blueprint(main_bp)
app.register_blueprint(recruiter_bp, url_prefix='/recruiter')
app.register_blueprint(jobseeker_bp, url_prefix='/jobseeker')

# Helper function to check allowed file extensions
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

app.jinja_env.globals.update(allowed_file=allowed_file)

# Create database tables
with app.app_context():
    db.create_all()

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', error='Page not found'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', error='Internal server error'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
