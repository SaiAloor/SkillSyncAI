# Import the 'streamlit' toolkit for building the webpage
import streamlit as st
# Import our "brain" from the other file
from Code import analyze_fit

# --- Page Configuration and Title (CHANGED) ---
st.set_page_config(page_title="SkillSync AI", layout="wide")
st.title("🤖 SkillSync AI")
st.write("Sync your skills with your next career opportunity.")

# st.columns(2) creates a side-by-side layout
col1, col2 = st.columns(2)

# This creates a text box in the first column
with col1:
    st.header("Your Resume")
    resume_text = st.text_area("Paste your resume text here...", height=400)

# This creates a text box in the second column
with col2:
    st.header("Job Description")
    jd_text = st.text_area("Paste the job description text here...", height=400)

# The button text is now updated (CHANGED)
if st.button("Sync Skills ✨"):
    # First, check if both text boxes have text in them
    if resume_text and jd_text:
        # The spinner message is updated (CHANGED)
        with st.spinner("Syncing your skills..."):
            results = analyze_fit(resume_text, jd_text) # Run our analysis!

        # --- Display the Results ---
        # The results header is updated (CHANGED)
        st.header("Sync Report")
        
        score_percent = round(results["score"] * 100)
        # The score subheader is updated (CHANGED)
        st.subheader(f"Overall Skill Sync Score: {score_percent}%")
        st.progress(score_percent)

        st.subheader("Keyword Analysis")
        # The success message is updated (CHANGED)
        st.success(f"✅ Synced Skills: {', '.join(results['matching_keywords'])}")
        # The warning message is updated to be more encouraging (CHANGED)
        st.warning(f"🔄 Skills to Develop: {', '.join(results['missing_keywords'])}")

    else:
        # st.error() shows a red error box if something is missing
        st.error("Please paste text into both boxes.")