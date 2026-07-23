"""
MEDOR - Gradio Application
"""

import gradio as gr
import tempfile
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")


from medor.extract import extract_text
from medor.parser import parse_medical_report
from medor.ranges import analyze_report
from medor.utils import generate_final_report



def analyze_medical_report(file):

    """
    Complete MEDOR pipeline.
    """

    file_path = file.name


    text = extract_text(file_path)


    parsed = parse_medical_report(
        text,
        GROQ_API_KEY
    )


    analyzed = analyze_report(parsed)


    final = generate_final_report(
        analyzed,
        GROQ_API_KEY
    )


    output = ""

    output += "===== OVERALL SUMMARY =====\n\n"

    output += final["summary"]


    output += "\n\n===== ABNORMAL RESULTS =====\n\n"


    for item in final["abnormal_results"]:

        output += (
            f"{item['test_name']} : "
            f"{item['flag']}\n"
        )

        output += (
            item["explanation"]
            +
            "\n\n"
        )


    output += "\n===== NORMAL RESULTS =====\n\n"


    for item in final["normal_results"]:

        output += (
            f"✓ {item['test_name']}\n"
        )


    output += (
        "\n\nDISCLAIMER:\n"
        "This information is for educational purposes only "
        "and is not a medical diagnosis."
    )


    return output



demo = gr.Interface(

    fn=analyze_medical_report,

    inputs=gr.File(
        label="Upload Medical Report"
    ),

    outputs=gr.Textbox(
        label="MEDOR Analysis",
        lines=40
    ),

    title="🩺 MEDOR - Medical Report Decoder",

    description=(
        "Upload your laboratory report and get "
        "a simple explanation."
    )
)
if __name__ == "__main__":
    demo.launch(share=True)