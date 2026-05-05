import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def analyse_symptoms(symptoms: str) -> dict:
    prompt = f"""
    You are a medical triage assistant. A patient describes 
    their symptoms. Analyse them carefully.
    
    Patient symptoms: {symptoms}
    
    Respond ONLY in this JSON format:
    {{
        "urgency": "EMERGENCY or SEE_DOCTOR or MONITOR_AT_HOME",
        "possible_conditions": ["condition1", "condition2"],
        "advice": "clear simple advice in 2-3 sentences",
        "disclaimer": "This is not medical advice. Always consult a doctor."
    }}
    
    Rules:
    - EMERGENCY: symptoms that could be life threatening
    - SEE_DOCTOR: symptoms needing medical attention within 24-48hrs  
    - MONITOR_AT_HOME: mild symptoms that can be managed at home
    - Always include the disclaimer
    - Never diagnose definitively — say possible or may indicate
    - Respond ONLY with the JSON, nothing else
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    response_text = response.choices[0].message.content
    return json.loads(response_text)