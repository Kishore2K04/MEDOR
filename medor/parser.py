"""
MEDOR - Medical Parser Module
"""

import json
from groq import Groq


def create_client(api_key):
    """
    Create and return a Groq client.
    """
    return Groq(api_key=api_key)


def parse_medical_report(report_text, api_key):
    """
    Parse extracted medical report text into structured JSON.
    """

    client = create_client(api_key)

    prompt = f"""
You are an expert medical laboratory report parser.

Extract every laboratory test from the report.

Return ONLY valid JSON.

Return a JSON array.

Each object must contain exactly these fields:

[
    {{
        "test_name": "",
        "value": "",
        "unit": "",
        "reference_range": ""
    }}
]

If any field is unavailable, leave it as an empty string.

Medical Report:

{report_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    return json.loads(content)
