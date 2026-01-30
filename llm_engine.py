import openai
from memory import fetch_past_insights

openai.api_key = "sk-xxxxxxxxxxxxxxxx"

def run_llm_analysis(name, description):
    past_insights = fetch_past_insights(name)
    memory_context = "\n".join(past_insights) if past_insights else "None"

    prompt = f"""
You are an expert business, startup, and ethical intelligence analyst.

Startup/Product Name: {name}
Description: {description}

Past Learned Insights:
{memory_context}

Provide a structured analysis with:
1. Verified Overview
2. Pros
3. Cons
4. Market Stability (0–100)
5. Success Probability (0–100)
6. Ethical Risk (0–100)
7. Profit or Loss Outlook
8. Startup Stability
9. 3–5 Year Future Prediction

Be realistic, neutral, and decision-focused.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    return response.choices[0].message.content.strip()
