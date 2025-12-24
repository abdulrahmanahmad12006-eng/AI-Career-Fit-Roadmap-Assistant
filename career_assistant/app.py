import streamlit as st
import pandas as pd
from fpdf import FPDF
import base64
from src.parse_cv import parse_cv
from src.parse_job import parse_job_description
from src.match_engine import calculate_match, recommend_careers
from src.roadmap import generate_roadmap
from src.utils import load_nlp

# Page Config
st.set_page_config(
    page_title="AI Career Fit Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    /* Global Theme */
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    
    /* Headers */
    h1, h2, h3 {
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 600;
    }
    
    .main-header {
        font-size: 3.5rem;
        background: -webkit-linear-gradient(45deg, #00C9FF, #92FE9D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 800;
    }
    
    /* Cards */
    .card {
        background-color: #262730;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    
    /* Score Circle */
    .score-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 20px 0;
    }
    .score-circle {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        background: #1e1e1e;
        border: 8px solid #00C9FF;
        box-shadow: 0 0 20px rgba(0, 201, 255, 0.3);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .score-value {
        font-size: 3.5rem;
        font-weight: bold;
        color: #ffffff;
    }
    .score-label {
        font-size: 1rem;
        color: #aaaaaa;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        padding: 6px 12px;
        margin: 4px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 500;
        transition: transform 0.2s;
    }
    .skill-tag:hover {
        transform: scale(1.05);
    }
    .tag-match {
        background: linear-gradient(90deg, #11998e, #38ef7d);
        color: #000;
        box-shadow: 0 2px 5px rgba(56, 239, 125, 0.2);
    }
    .tag-missing {
        background: linear-gradient(90deg, #ff416c, #ff4b2b);
        color: #fff;
        box-shadow: 0 2px 5px rgba(255, 75, 43, 0.2);
    }
    
    /* Roadmap Items */
    .roadmap-item {
        background-color: #1e1e1e;
        border-left: 4px solid #00C9FF;
        padding: 15px;
        margin-bottom: 15px;
        border-radius: 0 8px 8px 0;
    }
    .project-box {
        background-color: #2d2d2d;
        padding: 10px;
        border-radius: 5px;
        margin-top: 10px;
        border: 1px dashed #555;
    }
</style>
""", unsafe_allow_html=True)

def create_pdf_report(match_score, present_skills, missing_skills, roadmap):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(0, 50, 100)
    pdf.cell(0, 15, "AI Career Fit Report", ln=True, align="C")
    
    pdf.set_font("Arial", "", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(10)
    
    # Score
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Match Score: {match_score}%", ln=True)
    pdf.ln(5)
    
    # Skills
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Skill Analysis", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 6, f"Matches: {', '.join(present_skills.keys()) if present_skills else 'None'}")
    pdf.ln(2)
    pdf.multi_cell(0, 6, f"Missing: {', '.join(missing_skills.keys()) if missing_skills else 'None'}")
    pdf.ln(10)
    
    # Roadmap
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Personalized Roadmap", ln=True)
    
    for item in roadmap:
        skill = item['skill']
        cat = item['category']
        why = item['why']
        project = item['project']
        
        pdf.set_font("Arial", "B", 12)
        pdf.set_text_color(0, 100, 200)
        pdf.cell(0, 8, f"{skill} ({cat})", ln=True)
        
        pdf.set_text_color(50, 50, 50)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, f"Why: {why}")
        
        pdf.set_font("Arial", "I", 10)
        pdf.multi_cell(0, 5, f"Project: {project}")
        pdf.ln(4)
        
    return pdf.output(dest="S").encode("latin-1")

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2083/2083256.png", width=80)
    st.title("Career Assistant")
    st.markdown("---")
    uploaded_file = st.file_uploader("📄 Upload CV (PDF)", type=["pdf"])
    job_description = st.text_area("📋 Paste Job Description", height=300, placeholder="Paste the full job description here...")
    
    st.markdown("---")
    analyze_btn = st.button("🚀 Analyze Match", type="primary", use_container_width=True)
    
    st.markdown("### ℹ️ About")
    st.caption("Runs 100% locally. Powered by Spacy & Python.")

# Main Content
st.markdown('<div class="main-header">AI Career Fit & Roadmap</div>', unsafe_allow_html=True)

if analyze_btn:
    if not uploaded_file or not job_description:
        st.error("⚠️ Please upload a CV and paste a Job Description to proceed.")
    else:
        with st.spinner("🔮 Analyzing your profile..."):
            # Load NLP (cached)
            nlp = load_nlp()
            
            # Parse
            cv_text, cv_skills = parse_cv(uploaded_file.read())
            jd_skills = parse_job_description(job_description)
            
            # Match
            score, missing, present = calculate_match(jd_skills, cv_skills)
            
            # Roadmap
            roadmap = generate_roadmap(missing)
            
            # --- RESULTS UI ---
            
            # Section 1: Score
            st.markdown("### 🎯 Match Analysis")
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown(f"""
                <div class="score-container">
                    <div class="score-circle">
                        <div class="score-value">{score}%</div>
                        <div class="score-label">Match Score</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if score >= 80:
                    st.success("🌟 Excellent Match! You are a strong candidate.")
                elif score >= 50:
                    st.warning("📈 Good Potential. Focus on the missing skills below.")
                else:
                    st.error("🚧 Significant Gaps. Follow the roadmap to upskill.")
            
            st.markdown("---")
            
            # Section 2: Skill Comparison
            c1, c2 = st.columns(2)
            
            with c1:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("✅ You Have")
                if present:
                    for skill in present:
                        st.markdown(f'<span class="skill-tag tag-match">{skill}</span>', unsafe_allow_html=True)
                else:
                    st.info("No matching skills found yet.")
                st.markdown('</div>', unsafe_allow_html=True)
                    
            with c2:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("❌ You Need")
                if missing:
                    for skill in missing:
                        st.markdown(f'<span class="skill-tag tag-missing">{skill}</span>', unsafe_allow_html=True)
                else:
                    st.success("🎉 No missing skills! You are fully qualified.")
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Section 3: Roadmap
            st.subheader("🗺️ Your Personalized Roadmap")
            
            if not roadmap:
                st.balloons()
                st.success("You are ready to apply! Good luck!")
            else:
                # Group by category
                roadmap_by_cat = {}
                for item in roadmap:
                    cat = item['category']
                    if cat not in roadmap_by_cat:
                        roadmap_by_cat[cat] = []
                    roadmap_by_cat[cat].append(item)
                
                for cat, items in roadmap_by_cat.items():
                    with st.expander(f"📚 {cat} ({len(items)} items)", expanded=True):
                        for item in items:
                            st.markdown(f"""
                            <div class="roadmap-item">
                                <h4>{item['skill']}</h4>
                                <p><strong>Why:</strong> {item['why']}</p>
                                <p><strong>Steps:</strong></p>
                                <ul>
                                    {''.join([f'<li>{step}</li>' for step in item['steps']])}
                                </ul>
                                <div class="project-box">
                                    <strong>💡 Project Idea:</strong> {item['project']}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
            
            # Section 4: Download
            st.markdown("---")
            col_d1, col_d2, col_d3 = st.columns([1, 2, 1])
            with col_d2:
                pdf_bytes = create_pdf_report(score, present, missing, roadmap)
                st.download_button(
                    label="📥 Download Full PDF Report",
                    data=pdf_bytes,
                    file_name="career_fit_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            
            # Section 5: Career Recommendations
            st.markdown("---")
            st.subheader("🚀 Alternative Career Paths")
            st.caption("Based on your current skills, you might also be a good fit for:")
            
            recommendations = recommend_careers(cv_skills)
            
            if recommendations:
                cols = st.columns(len(recommendations))
                for idx, rec in enumerate(recommendations):
                    with cols[idx]:
                        st.markdown(f"""
                        <div class="card" style="text-align: center;">
                            <h3 style="color: #00C9FF;">{rec['role']}</h3>
                            <div style="font-size: 2rem; font-weight: bold; margin: 10px 0;">{rec['score']}%</div>
                            <p style="font-size: 0.8rem; color: #aaa;">Match Score</p>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.info("Add more skills to your CV to get career recommendations!")

else:
    # Landing Page State
    st.markdown("""
    <div style="text-align: center; padding: 50px;">
        <h3>👋 Welcome!</h3>
        <p>Upload your CV and a Job Description to see how well you match.</p>
        <p style="color: #666;">We analyze your skills, find gaps, and build a custom learning path.</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    import sys
    import os
    if os.getenv("STREAMLIT_RUN") is None:
        # This block runs if the user executes 'python app.py' instead of 'streamlit run app.py'
        print("\n\n" + "="*60)
        print("  ⚠️  WARNING: You are running this script directly with Python.")
        print("     To launch the App, you must use Streamlit.")
        print("\n  👉  Run this command instead:")
        print("      python -m streamlit run app.py")
        print("="*60 + "\n\n")
