"""
MEDOR - Overall Summary Module
"""

import json
from groq import Groq


DISCLAIMER = (
    "This summary is for general educational purposes only "
    "and is not a medical diagnosis. "
    "Please consult a qualified healthcare professional "
    "for medical advice."
)


def create_client(api_key):
    """
    Create Groq client.
    """

    return Groq(api_key=api_key)



def generate_summary(report, api_key):
    """
    Generate an overall health summary.
    """

    client = create_client(api_key)

    report_json = json.dumps(
        report,
        indent=2
    )


    prompt = f"""
You are a medical education assistant.

Analyze the following laboratory report results.

Create a short overall summary for a non-medical person.

Include:

1. General overview of the report.
2. Important abnormal findings.
3. What the abnormal results may generally indicate.
4. What questions the person can discuss with their doctor.

Do NOT diagnose.
Do NOT provide treatment instructions.

Keep the language simple and reassuring.

Report Data:

{report_json}
"""


    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )


    return response.choices[0].message.content
