# Database of skills for extraction and categorization

# Categories
CAT_LANG = "Programming Languages"
CAT_AI = "AI / Machine Learning"
CAT_CLOUD = "Cloud & DevOps"
CAT_DATA = "Data Engineering & Tools"
CAT_CONCEPT = "Concepts & Theory"
CAT_WEB = "Web Development"
CAT_SOFT = "Soft Skills" # Optional, maybe skip for now to focus on technical

# Skill Database
# Key: Normalized lower-case name
# Value: { "name": Display Name, "category": Category }

SKILL_DB = {
    # Programming Languages
    "python": {"name": "Python", "category": CAT_LANG},
    "java": {"name": "Java", "category": CAT_LANG},
    "c++": {"name": "C++", "category": CAT_LANG},
    "c#": {"name": "C#", "category": CAT_LANG},
    "javascript": {"name": "JavaScript", "category": CAT_LANG},
    "typescript": {"name": "TypeScript", "category": CAT_LANG},
    "golang": {"name": "Go", "category": CAT_LANG},
    "go": {"name": "Go", "category": CAT_LANG},
    "rust": {"name": "Rust", "category": CAT_LANG},
    "sql": {"name": "SQL", "category": CAT_LANG},
    "r": {"name": "R", "category": CAT_LANG},
    "scala": {"name": "Scala", "category": CAT_LANG},
    "julia": {"name": "Julia", "category": CAT_LANG},
    "swift": {"name": "Swift", "category": CAT_LANG},
    "kotlin": {"name": "Kotlin", "category": CAT_LANG},

    # AI / ML
    "pytorch": {"name": "PyTorch", "category": CAT_AI},
    "tensorflow": {"name": "TensorFlow", "category": CAT_AI},
    "keras": {"name": "Keras", "category": CAT_AI},
    "scikit-learn": {"name": "Scikit-Learn", "category": CAT_AI},
    "sklearn": {"name": "Scikit-Learn", "category": CAT_AI},
    "pandas": {"name": "Pandas", "category": CAT_AI},
    "numpy": {"name": "NumPy", "category": CAT_AI},
    "matplotlib": {"name": "Matplotlib", "category": CAT_AI},
    "seaborn": {"name": "Seaborn", "category": CAT_AI},
    "opencv": {"name": "OpenCV", "category": CAT_AI},
    "spacy": {"name": "Spacy", "category": CAT_AI},
    "nltk": {"name": "NLTK", "category": CAT_AI},
    "huggingface": {"name": "Hugging Face", "category": CAT_AI},
    "transformers": {"name": "Transformers", "category": CAT_AI},
    "llm": {"name": "LLM", "category": CAT_AI},
    "bert": {"name": "BERT", "category": CAT_AI},
    "gpt": {"name": "GPT", "category": CAT_AI},
    "langchain": {"name": "LangChain", "category": CAT_AI},
    "xgboost": {"name": "XGBoost", "category": CAT_AI},
    "lightgbm": {"name": "LightGBM", "category": CAT_AI},

    # Cloud & DevOps
    "aws": {"name": "AWS", "category": CAT_CLOUD},
    "azure": {"name": "Azure", "category": CAT_CLOUD},
    "gcp": {"name": "GCP", "category": CAT_CLOUD},
    "google cloud": {"name": "GCP", "category": CAT_CLOUD},
    "docker": {"name": "Docker", "category": CAT_CLOUD},
    "kubernetes": {"name": "Kubernetes", "category": CAT_CLOUD},
    "k8s": {"name": "Kubernetes", "category": CAT_CLOUD},
    "jenkins": {"name": "Jenkins", "category": CAT_CLOUD},
    "github actions": {"name": "GitHub Actions", "category": CAT_CLOUD},
    "gitlab ci": {"name": "GitLab CI", "category": CAT_CLOUD},
    "terraform": {"name": "Terraform", "category": CAT_CLOUD},
    "ansible": {"name": "Ansible", "category": CAT_CLOUD},
    "mlops": {"name": "MLOps", "category": CAT_CLOUD},
    "linux": {"name": "Linux", "category": CAT_CLOUD},
    "bash": {"name": "Bash", "category": CAT_CLOUD},

    # Data & Tools
    "spark": {"name": "Apache Spark", "category": CAT_DATA},
    "hadoop": {"name": "Hadoop", "category": CAT_DATA},
    "kafka": {"name": "Kafka", "category": CAT_DATA},
    "airflow": {"name": "Airflow", "category": CAT_DATA},
    "tableau": {"name": "Tableau", "category": CAT_DATA},
    "power bi": {"name": "Power BI", "category": CAT_DATA},
    "git": {"name": "Git", "category": CAT_DATA},
    "jira": {"name": "Jira", "category": CAT_DATA},
    "excel": {"name": "Excel", "category": CAT_DATA},

    # Concepts
    "nlp": {"name": "NLP", "category": CAT_CONCEPT},
    "computer vision": {"name": "Computer Vision", "category": CAT_CONCEPT},
    "deep learning": {"name": "Deep Learning", "category": CAT_CONCEPT},
    "machine learning": {"name": "Machine Learning", "category": CAT_CONCEPT},
    "reinforcement learning": {"name": "Reinforcement Learning", "category": CAT_CONCEPT},
    "statistics": {"name": "Statistics", "category": CAT_CONCEPT},
    "probability": {"name": "Probability", "category": CAT_CONCEPT},
    "agile": {"name": "Agile", "category": CAT_CONCEPT},
    "scrum": {"name": "Scrum", "category": CAT_CONCEPT},
    "ci/cd": {"name": "CI/CD", "category": CAT_CONCEPT},
    "rest api": {"name": "REST API", "category": CAT_CONCEPT},
    "graphql": {"name": "GraphQL", "category": CAT_CONCEPT},
    "microservices": {"name": "Microservices", "category": CAT_CONCEPT},
    "object oriented programming": {"name": "OOP", "category": CAT_CONCEPT},
    "oop": {"name": "OOP", "category": CAT_CONCEPT},
}

# Helper to get patterns for Spacy PhraseMatcher
def get_skill_patterns():
    # Returns list of lower-case strings to match
    return list(SKILL_DB.keys())
