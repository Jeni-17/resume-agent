from tools import match_score, extract_skills
from transformers import pipeline

# Load open-source LLM
llm = pipeline("text-generation", model="google/flan-t5-base")

def analyze_candidate(jd, resume):

    score = match_score(jd, resume)

    jd_skills = extract_skills(jd)
    resume_skills = extract_skills(resume)

    prompt = f"""
You are an AI Hiring Agent.

Job Description:
{jd}

Resume:
{resume}

Match Score: {score}

JD Skills: {jd_skills}
Candidate Skills: {resume_skills}

Tasks:
1. Explain if candidate is suitable
2. List strengths
3. List missing skills
4. Final decision: Hire / Maybe / Reject
"""

    result = llm(prompt, max_length=300)[0]['generated_text']

    return {
        "score": score,
        "analysis": result
    }


def run_agent(jd_text, resumes_dict):
    results = []

    for name, resume in resumes_dict.items():
        output = analyze_candidate(jd_text, resume)

        results.append({
            "name": name,
            "score": output["score"]
        })

    # Sort by score
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    # ✅ Return ONLY top 2
    return results[:2]