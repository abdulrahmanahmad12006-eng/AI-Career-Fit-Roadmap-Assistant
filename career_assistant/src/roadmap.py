from src.skills_data import CAT_LANG, CAT_AI, CAT_CLOUD, CAT_DATA, CAT_CONCEPT

# Specific roadmap content for popular skills
ROADMAP_DB = {
    "Python": {
        "why": "The dominant language for AI and Data Science.",
        "steps": [
            "Learn syntax, data structures (lists, dicts).",
            "Master OOP concepts.",
            "Practice with libraries like Pandas and NumPy."
        ],
        "project": "Build a CLI tool to automate a file management task."
    },
    "Docker": {
        "why": "Essential for containerizing applications and ensuring reproducibility.",
        "steps": [
            "Understand containers vs VMs.",
            "Write a Dockerfile for a simple Python app.",
            "Learn Docker Compose for multi-container apps."
        ],
        "project": "Containerize a Flask/Streamlit app and run it locally."
    },
    "Kubernetes": {
        "why": "The industry standard for container orchestration.",
        "steps": [
            "Understand Pods, Services, and Deployments.",
            "Set up a local cluster with Minikube.",
            "Deploy a simple app."
        ],
        "project": "Deploy a microservices demo app on Minikube."
    },
    "AWS": {
        "why": "Most widely used cloud platform.",
        "steps": [
            "Learn EC2 (Compute) and S3 (Storage).",
            "Understand IAM (Security).",
            "Deploy a static site."
        ],
        "project": "Host a static resume website on S3 with CloudFront."
    },
    "PyTorch": {
        "why": "Leading deep learning framework for research and production.",
        "steps": [
            "Understand Tensors and Autograd.",
            "Build a simple Neural Network.",
            "Train a model on MNIST."
        ],
        "project": "Build an image classifier for cats vs dogs."
    },
    "TensorFlow": {
        "why": "Major deep learning framework by Google.",
        "steps": [
            "Learn Keras API.",
            "Build a CNN.",
            "Understand Model Saving/Loading."
        ],
        "project": "Create a sentiment analysis model for movie reviews."
    },
    "SQL": {
        "why": "Fundamental for data retrieval and manipulation.",
        "steps": [
            "Learn SELECT, WHERE, JOINs.",
            "Understand Aggregations (GROUP BY).",
            "Practice Subqueries."
        ],
        "project": "Analyze a public dataset (e.g., sales data) using SQL."
    },
    "Git": {
        "why": "Version control is mandatory for any developer.",
        "steps": [
            "Learn init, add, commit, push.",
            "Understand branching and merging.",
            "Practice resolving conflicts."
        ],
        "project": "Collaborate on a dummy repo with a friend (or yourself)."
    }
}

# Generic fallbacks by category
GENERIC_ROADMAP = {
    CAT_LANG: {
        "why": "Core tool for building software.",
        "steps": ["Learn syntax.", "Build small scripts.", "Contribute to open source."],
        "project": "Build a small utility app."
    },
    CAT_AI: {
        "why": "Crucial for building intelligent systems.",
        "steps": ["Read documentation.", "Follow official tutorials.", "Implement a paper."],
        "project": "Build a model using this tool on a Kaggle dataset."
    },
    CAT_CLOUD: {
        "why": "Modern apps live in the cloud.",
        "steps": ["Create a free account.", "Deploy a Hello World.", "Learn security best practices."],
        "project": "Deploy a simple service using this technology."
    },
    CAT_DATA: {
        "why": "Data is the fuel for AI.",
        "steps": ["Learn data ingestion.", "Practice cleaning/processing.", "Visualize results."],
        "project": "Build a data pipeline."
    },
    CAT_CONCEPT: {
        "why": "Foundational knowledge enables better problem solving.",
        "steps": ["Read a textbook/article.", "Watch a lecture.", "Write a blog post explaining it."],
        "project": "Implement a proof-of-concept or write a technical article."
    }
}

def generate_roadmap(missing_skills):
    """
    Generates a learning roadmap for missing skills.
    Args:
        missing_skills: Dict {Skill: Category}
    Returns:
        List of dicts: [{skill, category, why, steps, project}]
    """
    roadmap = []
    
    for skill, category in missing_skills.items():
        entry = {
            "skill": skill,
            "category": category,
            "why": "",
            "steps": [],
            "project": ""
        }
        
        # Check specific DB
        if skill in ROADMAP_DB:
            data = ROADMAP_DB[skill]
            entry["why"] = data["why"]
            entry["steps"] = data["steps"]
            entry["project"] = data["project"]
        # Fallback to category generic
        elif category in GENERIC_ROADMAP:
            data = GENERIC_ROADMAP[category]
            entry["why"] = data["why"]
            entry["steps"] = data["steps"]
            entry["project"] = data["project"]
        else:
            # Ultimate fallback
            entry["why"] = "Important for your career growth."
            entry["steps"] = ["Check official docs.", "Find a tutorial.", "Practice."]
            entry["project"] = "Build a small demo."
            
        roadmap.append(entry)
        
    return roadmap
