# 🤖 AI Darbināts CV Vērtētājs

Projekta mērķis — izveidot Python lietotni, kas salīdzina darba aprakstu (JD) ar trim kandidātu CV un novērtē katra kandidāta atbilstību.

---

## 🧠 Funkcionalitāte

- Nolasa darba aprakstu (`jd.txt`) un 3 kandidātu CV (`cv1.txt`, `cv2.txt`, `cv3.txt`)
- Izmanto **Gemini Flash 2.5** modeli, lai analizētu atbilstību
- Sagatavo rezultātu kā:
  - JSON fails ar vērtējumu (`cv1.json`)
  - Markdown pārskats ar galvenajiem secinājumiem (`cv1_report.md`)

---

## 📁 Projekta struktūra
AI_CV_Project/
│
├── main_2.py # Galvenais skripts
├── llm.py # Gemini API pieprasījums un novērtējums
├── config.py # API konfigurācija
├── prompt.md # Oriģinālais Gemini prompt
├── README.md # Projekta apraksts
│
├── sample_inputs/ # Ievaddati
│ ├── jd.txt
│ ├── cv1.txt
│ ├── cv2.txt
│ └── cv3.txt
│
└── outputs/ # Rezultāti
├── cv1.json
├── cv1_report.md
├── cv2.json
├── cv2_report.md
├── cv3.json
├── cv3_report.md

---

## ⚙️ Tehnoloģijas
- 🐍 Python 3.12  
- 🌐 Google Gemini Flash 2.5 API  
- 📦 Bibliotēka: `google-generativeai`

---

## 🚀 Lietošana
1. Instalē atkarības:
   ```bash
   pip install google-generativeai
Ievadi savu API atslēgu failā config.py:

API_KEY = "tavs_API_key"


Palaid galveno failu:

python main_2.py


Rezultāti tiks saglabāti mapē outputs/.