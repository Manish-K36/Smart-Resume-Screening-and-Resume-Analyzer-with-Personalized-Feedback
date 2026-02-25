"""
Similarity Calculator - Calculate cosine similarity using Sentence Transformers
"""

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load Sentence Transformer model
# This will download the model on first run
try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

def get_embeddings(texts):
    """
    Get embeddings for a list of texts
    
    Args:
        texts: List of text strings
        
    Returns:
        Numpy array of embeddings
    """
    if not model:
        return None
    
    if isinstance(texts, str):
        texts = [texts]
    
    embeddings = model.encode(texts, convert_to_numpy=True)
    return embeddings

def calculate_cosine_similarity(text1, text2):
    """
    Calculate cosine similarity between two texts
    
    Args:
        text1: First text string
        text2: Second text string
        
    Returns:
        Float between 0 and 1 representing similarity
    """
    if not model:
        return 0.0
    
    # Get embeddings
    embeddings = model.encode([text1, text2], convert_to_numpy=True)
    
    # Calculate cosine similarity
    similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    
    return float(similarity)

def calculate_skill_similarity(job_skills, resume_skills):
    """
    Calculate skill match percentage between job and resume
    
    Args:
        job_skills: List of job required skills
        resume_skills: List of resume skills
        
    Returns:
        Float between 0 and 1 representing skill match
    """
    if not job_skills or not resume_skills:
        return 0.0
    
    # Convert to sets for comparison
    job_skills_set = set([s.lower() for s in job_skills])
    resume_skills_set = set([s.lower() for s in resume_skills])
    
    # Calculate match
    matching_skills = job_skills_set & resume_skills_set
    
    if len(job_skills_set) == 0:
        return 0.0
    
    match_percentage = len(matching_skills) / len(job_skills_set)
    
    return match_percentage

def rank_candidates(job_description, job_skills, resumes_data):
    """
    Rank candidates based on similarity to job description
    
    Args:
        job_description: Job description text
        job_skills: List of required skills
        resumes_data: List of resume dictionaries with 'text' and 'skills'
        
    Returns:
        List of resumes sorted by match score (descending)
    """
    if not resumes_data:
        return []
    
    # Get job embedding
    job_embedding = model.encode([job_description], convert_to_numpy=True)[0]
    
    ranked_resumes = []
    
    for resume in resumes_data:
        # Calculate text similarity
        resume_embedding = model.encode([resume.get('text', '')], convert_to_numpy=True)[0]
        text_similarity = cosine_similarity([job_embedding], [resume_embedding])[0][0]
        
        # Calculate skill match
        skill_similarity = calculate_skill_similarity(
            job_skills, 
            resume.get('skills', [])
        )
        
        # Weighted average (60% text, 40% skills)
        overall_score = (0.6 * text_similarity) + (0.4 * skill_similarity)
        
        ranked_resumes.append({
            **resume,
            'text_similarity': text_similarity,
            'skill_similarity': skill_similarity,
            'overall_score': overall_score
        })
    
    # Sort by overall score (descending)
    ranked_resumes.sort(key=lambda x: x['overall_score'], reverse=True)
    
    return ranked_resumes

def find_skill_gaps(job_skills, resume_skills):
    """
    Find missing skills in resume compared to job requirements
    
    Args:
        job_skills: List of job required skills
        resume_skills: List of resume skills
        
    Returns:
        Dictionary with 'missing_skills' and 'matched_skills'
    """
    job_skills_set = set([s.lower() for s in job_skills])
    resume_skills_set = set([s.lower() for s in resume_skills])
    
    missing_skills = job_skills_set - resume_skills_set
    matched_skills = job_skills_set & resume_skills_set
    
    return {
        'missing_skills': sorted(list(missing_skills)),
        'matched_skills': sorted(list(matched_skills)),
        'match_percentage': len(matched_skills) / len(job_skills_set) * 100 if job_skills_set else 0
    }
