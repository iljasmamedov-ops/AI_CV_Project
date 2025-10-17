import os
import json
import random

def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def fake_gemini_evaluation(jd, cv):
    # Простая "AI-имитация" сравнения
    keywords = ["Python", "AI", "datu", "analīze", "OpenAI", "machine learning"]
    score = sum(1 for k in keywords if k.lower() in cv.lower()) * 15 + random.randint(20, 40)
    score = min(score, 100)

    if score > 75:
        verdict = "strong match"
    elif score > 45:
        verdict = "possible match"
    else:
        verdict = "not a match"

    strengths = [k for k in keywords if k.lower() in cv.lower()]
    missing = [k for k in keywords if k.lower() not in cv.lower()]

    summary = f"Kandidāts {'ļoti labi' if verdict=='strong match' else 'daļēji' if verdict=='possible match' else 'vāji'} atbilst JD prasībām."

    return {
        "match_score": score,
        "summary": summary,
        "strengths": strengths,
        "missing_requirements": missing,
        "verdict": verdict
    }

def main():
    jd = load_text("sample_inputs/jd.txt")
    os.makedirs("outputs", exist_ok=True)

    for i in range(1, 4):
        cv_path = f"sample_inputs/cv{i}.txt"
        cv_text = load_text(cv_path)

        # Šeit imitējam Gemini Flash 2.5 atbildi
        result = fake_gemini_evaluation(jd, cv_text)

        # Saglabā JSON failu
        json_path = f"outputs/cv{i}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        # Izveido Markdown pārskatu
        report_path = f"outputs/cv{i}_report.md"
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# CV{i} vērtējums\n\n")
            f.write(f"**Atbilstība:** {result['match_score']}%\n\n")
            f.write(f"**Kopsavilkums:** {result['summary']}\n\n")
            f.write("**Stiprās puses:**\n")
            for s in result["strengths"]:
                f.write(f"- {s}\n")
            f.write("\n**Trūkstošās prasības:**\n")
            for m in result["missing_requirements"]:
                f.write(f"- {m}\n")
            f.write(f"\n**Verdikts:** {result['verdict']}\n")

        print(f"✅ Sagatavots: {json_path} un {report_path}")

if __name__ == "__main__":
    main()
print("\n✅ Projekts pabeigts veiksmīgi!")
print("📂 Rezultāti saglabāti mapē: outputs/")
