from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load Hugging Face model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Predefined skill keywords
SKILLS = [
    "python", "machine learning", "deep learning", "nlp",
    "langchain", "llm", "transformers", "hugging face",
    "api", "docker", "kubernetes", "sql", "data science"
]

def get_embedding(text):
    return model.encode([text])[0]

def extract_skills(text):
    text_lower = text.lower()
    found_skills = [skill for skill in SKILLS if skill in text_lower]
    return found_skills

def get_match_label(score):
    if score > 0.8:
        return "🔥 Strong Match"
    elif score > 0.6:
        return "✅ Good Match"
    else:
        return "⚠️ Weak Match"

def rank_resumes(jd_text, resumes_dict):
    jd_embedding = get_embedding(jd_text)
    jd_skills = extract_skills(jd_text)

    results = []

    for name, resume_text in resumes_dict.items():
        resume_embedding = get_embedding(resume_text)
        similarity = cosine_similarity(
            [jd_embedding], [resume_embedding]
        )[0][0]

        resume_skills = extract_skills(resume_text)

        matched_skills = list(set(jd_skills) & set(resume_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))

        result = {
            "name": name,
            "score": similarity,
            "label": get_match_label(similarity),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        }

        results.append(result)

    # Sort by score
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results