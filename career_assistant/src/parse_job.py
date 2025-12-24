import spacy
from spacy.matcher import PhraseMatcher
from src.utils import load_nlp, normalize_skill_name
from src.skills_data import SKILL_DB, get_skill_patterns

def extract_skills_from_text(text):
    """
    Extracts skills from raw text using Spacy PhraseMatcher.
    Returns a dictionary: { "Skill Name": "Category" }
    """
    nlp = load_nlp()
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    
    patterns = get_skill_patterns()
    # Create patterns for PhraseMatcher
    # We need to convert string patterns to Doc objects
    pattern_docs = [nlp.make_doc(p) for p in patterns]
    matcher.add("SKILLS", pattern_docs)
    
    doc = nlp(text)
    matches = matcher(doc)
    
    found_skills = {}
    
    for match_id, start, end in matches:
        span = doc[start:end]
        raw_text = span.text
        
        # Normalize and lookup
        canonical_name = normalize_skill_name(raw_text)
        
        if canonical_name:
            # Find category from DB (reverse lookup or re-lookup)
            # We need to find the key that produced this canonical name
            # But normalize_skill_name already looks up in SKILL_DB
            # We can just look up the canonical name in the DB values? 
            # No, SKILL_DB keys are lower case. 
            # Let's find the entry in SKILL_DB that matches the canonical name.
            # Actually, normalize_skill_name returns the Display Name.
            # We need to find the category for that Display Name.
            
            # Optimization: normalize_skill_name could return the whole dict or tuple
            # But let's just search SKILL_DB for the key corresponding to the raw_text (normalized)
            
            key = raw_text.lower().strip()
            if key in SKILL_DB:
                cat = SKILL_DB[key]["category"]
                found_skills[canonical_name] = cat
            else:
                # Fallback if normalization stripped something
                # Try to find any key that has this name
                for k, v in SKILL_DB.items():
                    if v["name"] == canonical_name:
                        found_skills[canonical_name] = v["category"]
                        break
                        
    return found_skills

def parse_job_description(text):
    """
    Wrapper to parse JD text.
    Returns dict of skills.
    """
    return extract_skills_from_text(text)
