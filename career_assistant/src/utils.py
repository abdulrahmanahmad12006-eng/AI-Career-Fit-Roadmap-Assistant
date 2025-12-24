import spacy
import re
import subprocess
import sys
from src.skills_data import SKILL_DB

_nlp = None

def load_nlp():
    global _nlp
    if _nlp:
        return _nlp
    
    try:
        _nlp = spacy.load("en_core_web_sm")
    except OSError:
        print("Spacy model not found. Downloading en_core_web_sm...")
        subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
        _nlp = spacy.load("en_core_web_sm")
    
    return _nlp

def normalize_skill_name(skill_raw):
    """
    Normalize skill name to match keys in SKILL_DB.
    1. Lowercase
    2. Strip whitespace
    3. Check if in DB
    """
    s = skill_raw.lower().strip()
    
    # Direct match
    if s in SKILL_DB:
        return SKILL_DB[s]["name"]
    
    # Try removing versions (e.g. "python 3")
    s_no_ver = re.sub(r'\s+\d+(\.\d+)*', '', s)
    if s_no_ver in SKILL_DB:
        return SKILL_DB[s_no_ver]["name"]
        
    return None # Not a recognized skill
