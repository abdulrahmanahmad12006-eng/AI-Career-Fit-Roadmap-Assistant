from src.career_data import CAREER_PROFILES

def calculate_match(jd_skills, cv_skills):
    """
    Compares JD skills and CV skills.
    
    Args:
        jd_skills: Dict {Skill: Category}
        cv_skills: Dict {Skill: Category}
        
    Returns:
        match_score: float (0-100)
        missing_skills: Dict {Skill: Category}
        present_skills: Dict {Skill: Category}
    """
    jd_set = set(jd_skills.keys())
    cv_set = set(cv_skills.keys())
    
    if not jd_set:
        return 0.0, {}, {}
    
    intersection = jd_set.intersection(cv_set)
    missing = jd_set - cv_set
    
    match_score = (len(intersection) / len(jd_set)) * 100
    
    missing_skills = {k: jd_skills[k] for k in missing}
    present_skills = {k: jd_skills[k] for k in intersection}
    
    return round(match_score, 1), missing_skills, present_skills

def recommend_careers(cv_skills):
    """
    Suggests careers based on skill overlap.
    Returns list of dicts: {role, match_percent, missing_skills}
    """
    user_skills_set = set(cv_skills.keys())
    recommendations = []
    
    for role, required_skills in CAREER_PROFILES.items():
        req_set = set(required_skills)
        match_count = len(user_skills_set.intersection(req_set))
        total_req = len(req_set)
        
        if total_req == 0:
            continue
            
        score = (match_count / total_req) * 100
        
        # Only recommend if there is at least some match
        if match_count >= 1:
            recommendations.append({
                "role": role,
                "score": round(score, 1),
                "matching_skills": list(user_skills_set.intersection(req_set))
            })
            
    # Sort by score descending
    recommendations.sort(key=lambda x: x["score"], reverse=True)
    
    return recommendations[:3] # Top 3
