# Import the toolkits we installed
import spacy
from sentence_transformers import SentenceTransformer, util

# --- Part 1: The Keyword Finder ---
nlp = spacy.load('en_core_web_sm') # Load the grammar model

def extract_keywords(text):
    # This function reads text and pulls out important words (like nouns).
    doc = nlp(text.lower())
    keywords = []
    for token in doc:
        # We only want words that are nouns and not common words like 'the', 'is', etc.
        if not token.is_stop and token.pos_ in ["NOUN", "PROPN"]:
            keywords.append(token.lemma_)
    return list(set(keywords)) # 'set()' removes any duplicate words


# --- Part 2: The Meaning Understander ---
model = SentenceTransformer('all-MiniLM-L6-v2') # Load the AI model

def calculate_similarity(resume_text, jd_text):
    # This function turns text into numbers, like GPS coordinates.
    # Similar texts will have coordinates that are close to each other.
    resume_embedding = model.encode(resume_text)
    jd_embedding = model.encode(jd_text)
    
    # This calculates how close the two "coordinates" are to get our score.
    cosine_scores = util.cos_sim(resume_embedding, jd_embedding)
    return cosine_scores.item()


# --- Part 3: The Main "Boss" Function ---
def analyze_fit(resume_text, jd_text):
    # This function runs all the other parts and gathers the results.
    score = calculate_similarity(resume_text, jd_text)
    resume_keywords = set(extract_keywords(resume_text))
    jd_keywords = set(extract_keywords(jd_text))
    missing_keywords = jd_keywords - resume_keywords
    matching_keywords = jd_keywords.intersection(resume_keywords)
    
    # It returns everything in a neat package.
    return {
        "score": score,
        "matching_keywords": list(matching_keywords),
        "missing_keywords": list(missing_keywords)
    }