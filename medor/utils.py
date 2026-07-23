"""
MEDOR - Final Report Generator
"""

from medor.summary import generate_summary
from medor.explain import explain_report


def generate_final_report(analyzed_report, api_key):
    """
    Generate complete MEDOR output.
    """

    explained_report = explain_report(
        analyzed_report,
        api_key
    )


    summary = generate_summary(
        analyzed_report,
        api_key
    )


    abnormal = []

    normal = []


    for test in explained_report:

        if test["flag"] == "Normal":
            normal.append(test)

        else:
            abnormal.append(test)


    return {
        "summary": summary,
        "abnormal_results": abnormal,
        "normal_results": normal
    }
