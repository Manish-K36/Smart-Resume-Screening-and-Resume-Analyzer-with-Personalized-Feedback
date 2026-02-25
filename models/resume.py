"""
Resume Model - For uploaded resumes
"""

from db import db
from datetime import datetime

class Resume(db.Model):
    """Resume model for storing uploaded resumes"""
    __tablename__ = 'resumes'
    
    id = db.Column(db.Integer, primary_key=True)
    jobseeker_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'))
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.String(10))  # pdf, doc, docx
    extracted_text = db.Column(db.Text)  # Extracted text from resume
    extracted_skills = db.Column(db.Text)  # Comma-separated skills
    experience_years = db.Column(db.Float)
    education = db.Column(db.String(200))
    match_score = db.Column(db.Float)  # Similarity score with job
    analysis_complete = db.Column(db.Boolean, default=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Resume {self.original_filename}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'jobseeker_id': self.jobseeker_id,
            'job_id': self.job_id,
            'filename': self.filename,
            'original_filename': self.original_filename,
            'extracted_skills': self.extracted_skills,
            'experience_years': self.experience_years,
            'education': self.education,
            'match_score': self.match_score,
            'uploaded_at': self.uploaded_at.isoformat() if self.uploaded_at else None
        }
