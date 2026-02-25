"""
Job Seeker Routes - Resume analysis and job matching
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

jobseeker_bp = Blueprint('jobseeker', __name__)

@jobseeker_bp.route('/')
def dashboard():
    """Job seeker dashboard"""
    return render_template('jobseeker/dashboard.html')

@jobseeker_bp.route('/upload-resume', methods=['GET', 'POST'])
def upload_resume():
    """Upload and analyze resume"""
    if request.method == 'POST':
        # Check if file was uploaded
        if 'resume' not in request.files:
            flash('No file uploaded', 'error')
            return redirect(url_for('jobseeker.upload_resume'))
        
        file = request.files['resume']
        
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(url_for('jobseeker.upload_resume'))
        
        if file:
            filename = secure_filename(file.filename)
            # TODO: Save file and analyze resume
            flash('Resume uploaded successfully!', 'success')
            return redirect(url_for('jobseeker.resume_analysis'))
    
    return render_template('jobseeker/upload_resume.html')

@jobseeker_bp.route('/resume-analysis')
def resume_analysis():
    """View resume analysis results"""
    return render_template('jobseeker/resume_analysis.html')

@jobseeker_bp.route('/job-matches')
def job_matches():
    """View matching jobs"""
    return render_template('jobseeker/job_matches.html')

@jobseeker_bp.route('/skill-gap')
def skill_gap():
    """View skill gap analysis"""
    return render_template('jobseeker/skill_gap.html')

@jobseeker_bp.route('/feedback')
def feedback():
    """View personalized feedback"""
    return render_template('jobseeker/feedback.html')

@jobseeker_bp.route('/profile')
def profile():
    """View/Edit profile"""
    return render_template('jobseeker/profile.html')
