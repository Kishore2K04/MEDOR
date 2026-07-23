"""
MEDOR - Medical Explanation Module
"""

from groq import Groq


DISCLAIMER = (
    "This information is for general educational purposes only "
    "and is not a medical diagnosis. Please consult a qualified "
    "healthcare professional for medical advice."
)


def create_client(api_key):
    """
    Create Groq client.
    """

    return Groq(api_key=api_key)



def explain_test(test, api_key):
    """
    Generate a simple explanation for one test.
    """

    client = create_client(api_key)

    prompt = f"""
You are a medical education assistant.

Explain this laboratory test result in simple language.

Do NOT diagnose the patient.

Explain:
1. What this test measures.
2. Whether the value is normal, low, or high.
3. Possible general reasons for this result.
4. Questions the person can ask their doctor.

Test Information:

Name:
{test["test_name"]}

Value:
{test["value"]} {test["unit"]}

Reference Range:
{test["reference_range"]}

Status:
{test["flag"]}

Return the explanation in a short, clear format.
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



def explain_report(report, api_key):
    """
    Add explanations to all abnormal tests.
    """

    explained_report = []

    for test in report:

        updated_test = test.copy()

        if test["flag"] != "Normal":

            updated_test["explanation"] = explain_test(
                test,
                api_key
            )

        else:

            updated_test["explanation"] = (
                "This value is within the provided reference range."
            )

        explained_report.append(updated_test)

    return explained_report
