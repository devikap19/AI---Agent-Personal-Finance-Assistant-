from google import genai
from groq import Groq
import os
import time
from dotenv import load_dotenv

load_dotenv()

gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def call_llm(prompt):
    # -------------------------
    # 1. TRY GEMINI (with retry)
    # -------------------------
    for attempt in range(2):
        try:
            response = gemini_client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()

            return {
                "response": text,
                "provider": "gemini"
            }

        except Exception as e:
            print(f"⚠️ Gemini attempt {attempt+1} failed:", e)
            time.sleep(1)

    # -------------------------
    # 2. FALLBACK TO GROQ
    # -------------------------
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        text = response.choices[0].message.content.strip()

        return {
            "response": text,
            "provider": "groq"
        }

    except Exception as e:
        print("❌ Groq also failed:", e)

        return {
            "response": None,
            "provider": None,
            "error": "LLM_UNAVAILABLE"
        }