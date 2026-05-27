import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract_keywords(text):
    text = text.lower()
    words = re.findall(r'\b[a-z]{3,}\b', text)
    return set(words)

def get_match_score(resume_text, jd_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, jd_text])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)

def get_missing_keywords(resume_text, jd_text):
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)
    missing = jd_keywords - resume_keywords
    common_words = {"and", "the", "for", "with", "that", "this", 
                    "are", "you", "have", "will", "from", "our",
                    "your", "they", "what", "can", "not", "but"}
    missing = missing - common_words
    return sorted(list(missing))