"""
Feedback Generator - Generate personalized feedback for candidates
"""

def generate_feedback(resume_skills, job_skills=None, job_description=None):
    """
    Generate personalized feedback based on resume analysis
    
    Args:
        resume_skills: List of skills extracted from resume
        job_skills: Optional list of job required skills
        job_description: Optional job description text
        
    Returns:
        Dictionary with feedback sections
    """
    feedback = {
        'strengths': [],
        'weaknesses': [],
        'recommendations': [],
        'skill_gaps': [],
        'overall_summary': ''
    }
    
    # Analyze strengths
    technical_skills = [s for s in resume_skills if is_technical_skill(s)]
    soft_skills = [s for s in resume_skills if is_soft_skill(s)]
    
    if technical_skills:
        feedback['strengths'].append(f"Strong technical skills: {', '.join(technical_skills[:5])}")
    
    if soft_skills:
        feedback['strengths'].append(f"Good soft skills: {', '.join(soft_skills[:5])}")
    
    if len(resume_skills) >= 10:
        feedback['strengths'].append("Diverse skill set demonstrated in resume")
    else:
        feedback['weaknesses'].append("Limited skills showcased - consider expanding skill section")
    
    # Analyze skill gaps if job specified
    if job_skills:
        job_skills_lower = [s.lower() for s in job_skills]
        resume_skills_lower = [s.lower() for s in resume_skills]
        
        missing = set(job_skills_lower) - set(resume_skills_lower)
        
        if missing:
            feedback['skill_gaps'] = sorted(list(missing))
            feedback['recommendations'].append(
                f"Consider learning: {', '.join(list(missing)[:5])}"
            )
        else:
            feedback['strengths'].append("All required skills are present!")
    
    # Generate recommendations
    if not technical_skills:
        feedback['recommendations'].append("Add technical skills relevant to your target job")
    
    if len(resume_skills) < 5:
        feedback['recommendations'].append("Expand your skills section with more relevant technologies")
    
    feedback['recommendations'].append("Quantify achievements with numbers and metrics")
    feedback['recommendations'].append("Include relevant certifications if applicable")
    feedback['recommendations'].append("Tailor resume for each job application")
    
    # Overall summary
    match_count = 0
    if job_skills:
        job_skills_lower = [s.lower() for s in job_skills]
        resume_skills_lower = [s.lower() for s in resume_skills]
        match_count = len(set(job_skills_lower) & set(resume_skills_lower))
        match_percentage = (match_count / len(job_skills_lower)) * 100 if job_skills_lower else 0
        
        if match_percentage >= 80:
            feedback['overall_summary'] = f"Excellent match! You have {match_percentage:.0f}% of required skills."
        elif match_percentage >= 50:
            feedback['overall_summary'] = f"Good match with {match_percentage:.0f}% of required skills. Some gaps to address."
        else:
            feedback['overall_summary'] = f"Low match ({match_percentage:.0f}%). Consider upskilling in required areas."
    else:
        feedback['overall_summary'] = f"Resume contains {len(resume_skills)} identified skills."
    
    return feedback

def generate_recruiter_feedback(candidate_data, job_requirements):
    """
    Generate feedback for recruiter about a candidate
    
    Args:
        candidate_data: Dictionary with candidate info
        job_requirements: Dictionary with job requirements
        
    Returns:
        Dictionary with recruiter feedback
    """
    feedback = {
        'summary': '',
        'pros': [],
        'cons': [],
        'interview_recommendation': '',
        'technical_fit': 0,
        'experience_fit': 0
    }
    
    resume_skills = candidate_data.get('skills', [])
    job_skills = job_requirements.get('skills', [])
    
    # Calculate fit scores
    if job_skills:
        job_skills_lower = [s.lower() for s in job_skills]
        resume_skills_lower = [s.lower() for s in resume_skills]
        
        matched = set(job_skills_lower) & set(resume_skills_lower)
        feedback['technical_fit'] = (len(matched) / len(job_skills_lower)) * 100
    
    # Pros
    if feedback['technical_fit'] >= 70:
        feedback['pros'].append("Strong technical skill match")
    if candidate_data.get('experience_years', 0) >= job_requirements.get('experience', 0):
        feedback['pros'].append("Meets experience requirements")
    
    # Cons
    if feedback['technical_fit'] < 50:
        feedback['cons'].append("Limited technical skill match")
    if candidate_data.get('experience_years', 0) < job_requirements.get('experience', 0):
        feedback['cons'].append("Below required experience level")
    
    # Interview recommendation
    if feedback['technical_fit'] >= 70:
        feedback['interview_recommendation'] = "Strong candidate - recommend interview"
    elif feedback['technical_fit'] >= 50:
        feedback['interview_recommendation'] = "Consider for interview"
    else:
        feedback['interview_recommendation'] = "May not be the best fit"
    
    return feedback

def is_technical_skill(skill):
    """Check if skill is technical"""
    technical_keywords = [
        'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'go', 'rust', 'php',
        'react', 'angular', 'vue', 'django', 'flask', 'spring', 'node',
        'mysql', 'postgresql', 'mongodb', 'redis', 'aws', 'azure', 'gcp',
        'docker', 'kubernetes', 'jenkins', 'git', 'linux', 'sql', 'html', 'css',
        'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'data',
        'api', 'rest', 'graphql', 'microservices'
    ]
    return skill.lower() in technical_keywords or any(kw in skill.lower() for kw in ['js', 'js', 'ai', 'ml', 'dev', 'tech'])

def is_soft_skill(skill):
    """Check if skill is soft skill"""
    soft_keywords = [
        'communication', 'leadership', 'teamwork', 'problem-solving', 'analytical',
        'critical thinking', 'time management', 'adaptability', 'creativity',
        'collaboration', 'presentation', 'negotiation'
    ]
    return skill.lower() in soft_keywords
