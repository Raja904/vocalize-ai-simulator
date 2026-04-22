import os
from dotenv import load_dotenv
from mistralai.client import Mistral

load_dotenv()
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
client = Mistral(api_key=MISTRAL_API_KEY)

def test_classification():
    # Simulated "difficult" transcript
    transcript = """
    Agent: Hi Aarav, I'm calling from NIAT about the AI Bootcamp.
    Lead: Hey, yes, I saw the ad but I have my 12th board exams starting next week. I'm really stressed.
    Agent: I understand. The sessions are only on Sundays, would that help?
    Lead: Maybe, but I really can't commit right now. Can you call me after two weeks?
    """
    
    classify_prompt = f"""
    Based on this transcript:
    \"\"\"{transcript}\"\"\"

    Classify the following fields (strictly comma-separated):
    - Call Connected (Yes/No)
    - Interest Level (Hot/Warm/Cold)
    - Call Outcome (Interested/Callback/Not interested/Wrong number/No answer)
    - Objection (The main concern, if any)
    - Next Action (Send link/Callback/Manual follow-up/Close)
    - Registration Status (Link shared/Not started/Closed)
    - Conversion Probability (0-100 based on interest level, objection strength, and engagement)
    - Brief Summary Note

    STRICT RULES:
    1. Only 'Interested' if they explicitly agree to get the link NOW.
    2. If they ask for more time or have exams, use 'Callback'.
    3. If they say 'Not now' or 'No', use 'Not interested' or 'Callback'.
    4. Conversion Probability should be low if there is a strong objection.

    Format: Yes,Warm,Callback,Exams,Callback,Not started,45,Needs time due to boards
    """
    
    response = client.chat.complete(
        model="mistral-large-latest",
        messages=[{"role": "user", "content": classify_prompt}]
    )
    print(f"RESULT: {response.choices[0].message.content.strip()}")

if __name__ == "__main__":
    test_classification()
