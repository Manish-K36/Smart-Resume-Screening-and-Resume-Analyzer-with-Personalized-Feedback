"""
Skill Extractor - Extract skills from resume text using spaCy
"""

import spacy
import re
from collections import Counter

# Load spaCy model
# Run: python -m spacy download en_core_web_sm
try:
    nlp = spacy.load('en_core_web_sm')
except:
    print("spaCy model not found. Run: python -m spacy download en_core_web_sm")
    nlp = None

# Common technical skills dictionary
TECHNICAL_SKILLS = {
    # Programming Languages
    'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'go', 'rust', 'php', 'swift',
    'kotlin', 'scala', 'perl', 'r', 'matlab', 'sql', 'html', 'css', 'typescript',
    
    # Web Frameworks
    'react', 'angular', 'vue', 'django', 'flask', 'spring', 'node.js', 'express',
    'rails', 'laravel', 'asp.net', 'next.js', 'nuxt.js',
    
    # Databases
    'mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sqlite', 'elasticsearch',
    'cassandra', 'dynamodb', 'firebase',
    
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'terraform', 'ansible',
    'ci/cd', 'git', 'github', 'gitlab', 'jira',
    
    # Data Science & ML
    'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'keras', 'pandas',
    'numpy', 'scikit-learn', 'nlp', 'computer vision', 'data analysis', 'data visualization',
    'tableau', 'power bi', 'excel',
    
    # Other Tech
    'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'linux', 'unix',
    'networking', 'security', 'testing', 'selenium', 'postman'
}

# Soft skills
SOFT_SKILLS = {
    'communication', 'leadership', 'teamwork', 'problem-solving', 'analytical',
    'critical thinking', 'time management', 'adaptability', 'creativity', 'collaboration',
    'presentation', 'negotiation', 'conflict resolution', 'decision making'
}

def extract_skills(text):
    """
    Extract skills from resume text using spaCy NER and pattern matching
    
    Args:
        text: Resume text string
        
    Returns:
        Dictionary with 'technical_skills', 'soft_skills', and 'all_skills'
    """
    if not text or not nlp:
        return {'technical_skills': [], 'soft_skills': [], 'all_skills': []}
    
    # Convert to lowercase for matching
    text_lower = text.lower()
    
    # Extract technical skills using pattern matching
    technical_found = set()
    for skill in TECHNICAL_SKILLS:
        # Use word boundary matching
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            technical_found.add(skill)
    
    # Extract soft skills
    soft_found = set()
    for skill in SOFT_SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            soft_found.add(skill)
    
    # Use spaCy for additional entity extraction
    doc = nlp(text)
    
    # Extract organizations (could be certifications, companies)
    orgs = [ent.text.lower() for ent in doc.ents if ent.label_ == 'ORG']
    
    return {
        'technical_skills': sorted(list(technical_found)),
        'soft_skills': sorted(list(soft_found)),
        'all_skills': sorted(list(technical_found | soft_found)),
        'organizations': orgs
    }

def extract_experience_years(text):
    """
    Extract years of experience from resume text
    
    Args:
        text: Resume text string
        
    Returns:
        Float representing years of experience
    """
    # Common patterns for experience
    patterns = [
        r'(\d+)\+?\s*(?:years|yrs)(?:\s+of)?\s+experience',
        r'experience[:\s]+(\d+)\+?\s*(?:years|yrs)',
        r'(\d+)\+?\s*(?:years|yrs)',
    ]
    
    years = []
    text_lower = text.lower()
    
    for pattern in patterns:
        matches = re.findall(pattern, text_lower)
        years.extend([int(m) for m in matches])
    
    if years:
        return max(years)  # Return maximum found
    return 0

def extract_education(text):
    """
    Extract education level from resume text
    
    Args:
        text: Resume text string
        
    Returns:
        String representing highest education
    """
    education_levels = {
        'phd': ['phd', 'ph.d', 'doctorate', 'doctoral'],
        'masters': ['master', 'm.tech', 'm.sc', 'mba', 'mca'],
        'bachelors': ['bachelor', 'b.tech', 'b.sc', 'bca', 'be', 'bs'],
        'diploma': ['diploma'],
        'high school': ['high school', 'hsc', 'ssc']
    }
    
    text_lower = text.lower()
    
    for level, keywords in education_levels.items():
        for keyword in keywords:
            if keyword in text_lower:
                return level
    
    return 'unknown'

def get_skill_category(skill_name):
    """
    Get category of a skill
    
    Args:
        skill_name: Name of the skill
        
    Returns:
        String representing skill category
    """
    skill_lower = skill_name.lower()
    
    if skill_lower in TECHNICAL_SKILLS:
        return 'Technical'
    elif skill_lower in SOFT_SKILLS:
        return 'Soft'
    else:
        return 'Unknown'
