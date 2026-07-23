"""
MEDOR - Range Analysis Module
"""

import re


def extract_range(reference_range):
    """
    Extract lower and upper limits from a range string.
    Example:
        "13.0 - 17.0"
        Returns:
        (13.0, 17.0)
    """

    numbers = re.findall(r"[-+]?\d*\.?\d+", reference_range)

    if len(numbers) < 2:
        return None

    return float(numbers[0]), float(numbers[1])


def analyze_test(test):
    """
    Analyze a single laboratory test.
    """

    result = test.copy()

    result["flag"] = "Unknown"

    try:

        value = float(result["value"])

        limits = extract_range(result["reference_range"])

        if limits is None:
            return result

        lower, upper = limits

        if value < lower:
            result["flag"] = "Low"

        elif value > upper:
            result["flag"] = "High"

        else:
            result["flag"] = "Normal"

    except Exception:
        result["flag"] = "Unknown"

    return result


def analyze_report(report):
    """
    Analyze every test in the report.
    """

    analyzed = []

    for test in report:
        analyzed.append(analyze_test(test))

    return analyzed
