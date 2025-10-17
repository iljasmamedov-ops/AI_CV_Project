import google.generativeai as genai
from config import API_KEY, MODEL_NAME, TEMPERATURE

# Настройка Gemini API
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

def evaluate_cv(jd_text, cv_text):
    """Отправляет JD и CV в Gemini и возвращает JSON-оценку"""
    prompt = f"""
    Compare the following job description and CV.
    Return JSON with fields:
    match_score, summary, strengths, missing_requirements, verdict.
    
    Job description:
    {jd_text}

    Candidate CV:
    {cv_text}
    """

    response = model.generate_content(prompt, generation_config={"temperature": TEMPERATURE})
    return response.text
