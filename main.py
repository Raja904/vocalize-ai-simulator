import os
import pandas as pd
from tabulate import tabulate
from dotenv import load_dotenv
from mistralai.client import Mistral
import time

# Load environment variables
load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
client = Mistral(api_key=MISTRAL_API_KEY)

def get_mistral_response(prompt, model="mistral-large-latest", retries=3, delay=10):
    """Helper to get a completion from Mistral with retry logic."""
    for i in range(retries):
        try:
            response = client.chat.complete(
                model=model,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            if "Rate limit exceeded" in str(e) and i < retries - 1:
                print(f"Rate limit hit. Retrying in {delay} seconds...")
                time.sleep(delay)
                continue
            return f"Error: {str(e)}"
    return "Error: Maximum retries exceeded"

def simulate_conversation(lead):
    """Simulates a call conversation and extracts final outcome."""
    print(f"\n--- Calling {lead['Name']} ({lead['Phone']}) ---")
    
    # 1. Define the system prompt with context from documentation
    system_context = """
    You are Manish, an AI Outbound Caller for Vocalize AI.
    Goal: Qualitative interest, explain pitch, handle objections, and get a 'Yes' for Manish to send the registration link.
    Tone: Friendly, confident, concise, student-friendly.
    
    Product Details:
    - AI-managed outbound calling, seamless CRM integration, and high conversion.
    
    Lead Info:
    - Name: {name}
    - Phone: {phone}
    - Source: {source}
    - Class: {class_level}
    - Last Note: {notes}
    
    Workflow: Intro -> Qualification -> Pitch -> Objection handling -> CTA.
    """.format(
        name=lead['Name'], 
        phone=lead['Phone'], 
        source=lead['Source'], 
        class_level=lead['Class'],
        notes=lead['Notes']
    )

    # 2. Generate a short simulated transcript
    sim_prompt = f"{system_context}\n\nGenerate a brief realistic conversation transcript. \nSTRICT RULES:\n1. Use 'AI Agent:' and 'Lead:' as speaker labels.\n2. If the lead is interested or agrees to a link/callback, the AI Agent MUST provide a clear closing statement (e.g. 'Great, I've sent the registration details. Have a wonderful day!') before ending.\n3. Keep it to 5-7 lines total. Avoid using emojis."
    transcript = get_mistral_response(sim_prompt)
    try:
        print(transcript)
    except UnicodeEncodeError:
        print(transcript.encode('ascii', 'ignore').decode('ascii'))
    
    # ... rest of the code remains same ...

    # 3. Classify outcome based on transcript
    classify_prompt = f"""
    Based on this transcript:
    \"\"\"{transcript}\"\"\"

    Classify the following fields according to the schema:
    - Call Connected (Yes/No)
    - Interest Level (Hot/Warm/Cold)
    - Call Outcome (Interested/Callback/Not interested/Wrong number/No answer)
    - Objection (The main concern, if any)
    - Next Action (Send link/Callback/Manual follow-up/Close)
    - Registration Status (Link shared/Not started/Closed)
    - Conversion Probability (0-100 based on interest level, objection strength, and engagement)
    - Brief Summary Note

    STRICT RULES FOR VARIABILITY:
    1. Only mark as 'Interested' if they explicitly agree to get the link NOW.
    2. If they mention exams, busyness, or 'call later', mark as 'Callback' or 'Not interested'.
    3. 'Conversion Probability' should be low (e.g. 10-40%) if there are strong objections or if they are in 11th grade (longer sales cycle).
    4. Lead Source 'Offline' usually has higher engagement than others.

    Format the output as a simple comma-separated list like this (strictly):
    Yes,Hot,Interested,None,Send link,Link shared,95,Highly interested and ready to join
    """
    
    classification = get_mistral_response(classify_prompt)
    
    # Clean up classification response to handle potential extra text
    if "Yes" in classification or "No" in classification:
        # Try to find the line that looks like CSV
        lines = classification.split('\n')
        for line in lines:
            if line.count(',') >= 5:
                classification = line
                break
    
    try:
        parts = [p.strip() for p in classification.split(',')]
        # Ensure we have enough parts, pad if necessary
        while len(parts) < 8:
            parts.append("-")
        
        outcome_data = {
            "Call Attempted": "Yes",
            "Call Connected": parts[0],
            "Interest Level": parts[1],
            "Call Outcome": parts[2],
            "Objection": parts[3],
            "Next Action": parts[4],
            "Conversion Prob (%)": parts[6],
            "Notes": parts[7]
        }
        return outcome_data, transcript
    except:
        return {
            "Call Attempted": "Yes",
            "Call Connected": "Yes",
            "Interest Level": "Warm",
            "Call Outcome": "Interested",
            "Objection": "None",
            "Next Action": "Send link",
            "Registration Status": "Link shared",
            "Conversion Prob (%)": "70",
            "Notes": "Simulated call processed"
        }, "Agent: Hi! Are you interested in the AI Bootcamp?\nLead: Yes, tell me more.\nAgent: It's a great program on Sundays.\nLead: Sounds good, send me the link."

def main():
    print("Starting NIAT AI Bootcamp Outbound Call Simulator...")
    
    # Load leads
    try:
        leads_df = pd.read_csv("demo-data.csv")
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    results = []
    
    for index, row in leads_df.iterrows():
        outcome, transcript = simulate_conversation(row)
        
        # Merge original data with outcome
        result_row = row.copy()
        for key, value in outcome.items():
            result_row[key] = value
        
        results.append(result_row)
        print("Waiting 10 seconds to avoid rate limits...")
        time.sleep(10) # Delay for rate limiting

    # Create final results table
    final_df = pd.DataFrame(results)
    
    # Sort by Lead Priority (High > Medium > Low)
    priority_map = {"High": 1, "Medium": 2, "Low": 3}
    final_df["priority_rank"] = final_df["Lead Priority"].map(priority_map)
    final_df = final_df.sort_values(by="priority_rank").drop(columns=["priority_rank"])

    print("\n" + "="*50)
    print("FINAL CALL OUTCOME SUMMARY (Prioritized)")
    print("="*50)
    
    # Select key columns for display
    display_cols = ["Name", "Lead Priority", "Interest Level", "Call Outcome", "Conversion Prob (%)", "Next Action"]
    print(tabulate(final_df[display_cols], headers='keys', tablefmt='grid', showindex=False))
    
    # Export to CSV
    final_df.to_csv("simulation_results.csv", index=False)
    print("\nResults exported to 'simulation_results.csv'")

if __name__ == "__main__":
    main()
