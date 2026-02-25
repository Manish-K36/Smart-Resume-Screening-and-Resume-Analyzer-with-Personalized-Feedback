"""
Job Model - For job postings
"""

from db import db
from datetime import datetime

class Job(db.Model):
    """Job model for job postings"""
    __tablename__ = 'jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    recruiter_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_title = db.Column(db.String(200), nullable=False)
    job_description = db.Column(db.Text, nullable=False)
    required_skills = db.Column(db.Text)  # Comma-separated skills
    experience_required = db.Column(db.String(50))
    location = db.Column(db.String(100))
    salary_range = db.Column(db.String(50))
    job_type = db.Column(db.String(50))  # Full-time, Part-time, Contract
    status = db.Column(db.String(20), default='active')  # active, closed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    resumes = db.relationship('Resume', backref='job', lazy=True)
    
    def __repr__(self):
        return f'<Job {self.job_title}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'job_title': self.job_title,
            'job_description': self.job_description,
            'required_skills': self.required_skills,
            'experience_required': self.experience_required,
            'location': self.location,
            'salary_range': self.salary_range,
            'job_type': self.job_type,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
