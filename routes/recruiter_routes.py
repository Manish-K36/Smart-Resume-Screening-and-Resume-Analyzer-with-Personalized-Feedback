"""
Recruiter Routes - Job posting and candidate ranking
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from db import db

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

recruiter_bp = Blueprint('recruiter', __name__)

@recruiter_bp.route('/')
def dashboard():
    """Recruiter dashboard"""
    return render_template('recruiter/dashboard.html')

@recruiter_bp.route('/post-job', methods=['GET', 'POST'])
def post_job():
    """Post a new job"""
    if request.method == 'POST':
        # Get form data
        job_title = request.form.get('job_title')
        job_description = request.form.get('job_description')
        required_skills = request.form.get('required_skills')
        experience_required = request.form.get('experience_required')
        
        # TODO: Save job to database
        flash('Job posted successfully!', 'success')
        return redirect(url_for('recruiter.dashboard'))
    
    return render_template('recruiter/post_job.html')

@recruiter_bp.route('/upload-resumes', methods=['GET', 'POST'])
def upload_resumes():
    """Upload multiple resumes for screening"""
    if request.method == 'POST':
        # Check if job is selected
        job_id = request.form.get('job_id')
        if not job_id:
            flash('Please select a job posting first', 'error')
            return redirect(url_for('recruiter.upload_resumes'))
        
        # Check if files were uploaded
        if 'resumes[]' not in request.files:
            flash('No files uploaded', 'error')
            return redirect(url_for('recruiter.upload_resumes'))
        
        files = request.files.getlist('resumes[]')
        
        # Process each file
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # TODO: Save file and process resume
                
        flash('Resumes uploaded successfully!', 'success')
        return redirect(url_for('recruiter.view_candidates'))
    
    # Get all jobs for dropdown
    # jobs = Job.query.all()
    return render_template('recruiter/upload_resumes.html')

@recruiter_bp.route('/view-candidates')
def view_candidates():
    """View ranked candidates"""
    return render_template('recruiter/view_candidates.html')

@recruiter_bp.route('/candidate/<int:candidate_id>')
def candidate_detail(candidate_id):
    """View detailed candidate profile"""
    return render_template('recruiter/candidate_detail.html', candidate_id=candidate_id)

@recruiter_bp.route('/skill-gap/<int:job_id>')
def skill_gap(job_id):
    """View skill gap analysis"""
    return render_template('recruiter/skill_gap.html', job_id=job_id)
