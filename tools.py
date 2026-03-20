from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    return model.encode([text])[0]

def match_score(jd, resume):
    jd_emb = get_embedding(jd)
    res_emb = get_embedding(resume)

    score = cosine_similarity([jd_emb], [res_emb])[0][0]
    return float(score)


def extract_skills(text):
    skills = ["python", "ai", "ml", "nlp", "llm", "langchain", "api"]
    return [s for s in skills if s in text.lower()]