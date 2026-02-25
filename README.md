# Smart Resume Screening System

A final year engineering project for AI-powered resume screening and personalized feedback.

## Project Overview

This is a Flask-based web application that helps:
- **Recruiters**: Post jobs, upload resumes, rank candidates, and analyze skill gaps
- **Job Seekers**: Upload resumes, analyze skills, find matching jobs, and get personalized feedback

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, Bootstrap 5
- **Database**: SQLite
- **NLP/ML**: 
  - Sentence Transformers (all-MiniLM-L6-v2) for semantic similarity
  - spaCy for skill extraction
  - scikit-learn for cosine similarity

## Project Structure

```
resume-screening-system/
├── app.py                    # Main Flask application
├── config.py                 # Configuration file
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── README.md                # This file
│
├── models/                  # Database models
│   ├── __init__.py
│   ├── user.py             # User model
│   ├── job.py              # Job posting model
│   ├── resume.py           # Resume model
│   └── skill.py            # Skill model
│
├── routes/                  # Application routes
│   ├── __init__.py
│   ├── main_routes.py      # Home, about, contact
│   ├── recruiter_routes.py # Recruiter functionality
│   └── jobseeker_routes.py # Job seeker functionality
│
├── utils/                   # Utility functions
│   ├── __init__.py
│   ├── resume_parser.py    # Extract text from PDF/DOCX
│   ├── skill_extractor.py  # Extract skills using spaCy
│   ├── similarity.py       # Calculate match scores
│   └── feedback_generator.py # Generate personalized feedback
│
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Homepage
│   ├── about.html          # About page
│   ├── contact.html        # Contact page
│   ├── error.html          # Error page
│   │
│   ├── recruiter/          # Recruiter templates
│   │   ├── dashboard.html
│   │   ├── post_job.html
│   │   ├── upload_resumes.html
│   │   ├── view_candidates.html
│   │   ├── candidate_detail.html
│   │   └── skill_gap.html
│   │
│   └── jobseeker/          # Job seeker templates
│       ├── dashboard.html
│       ├── upload_resume.html
│       ├── resume_analysis.html
│       ├── job_matches.html
│       ├── skill_gap.html
│       ├── feedback.html
│       └── profile.html
│
└── static/                 # Static files
    ├── css/
    │   └── style.css
    └── uploads/            # Uploaded files
```

## Installation

1. **Create a virtual environment**:
   
```
bash
   python -m venv venv
   
```

2. **Activate the virtual environment**:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

3. **Install dependencies**:
   
```
bash
   pip install -r requirements.txt
   
```

4. **Download spaCy model**:
   
```
bash
   python -m spacy download en_core_web_sm
   
```

5. **Run the application**:
   
```
bash
   python app.py
   
```

6. **Open in browser**:
   Navigate to `http://localhost:5000`

## Usage

### For Recruiters:
1. Go to Recruiter section from the navigation
2. Post a new job with required skills
3. Upload multiple resumes for screening
4. View ranked candidates
5. Analyze skill gaps

### For Job Seekers:
1. Go to Job Seeker section from the navigation
2. Upload your resume
3. View extracted skills
4. Find matching jobs
5. Get personalized feedback

## Features

- **Resume Parsing**: Extract text from PDF and DOCX files
- **Skill Extraction**: Automatically identify technical and soft skills
- **Semantic Matching**: Use Sentence Transformers for context-aware matching
- **Cosine Similarity**: Calculate match scores between resumes and job requirements
- **Skill Gap Analysis**: Identify missing skills
- **Personalized Feedback**: Get actionable recommendations

## License

This project is for educational purposes.
