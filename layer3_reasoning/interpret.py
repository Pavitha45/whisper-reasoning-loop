from shared.schema import VitalSignsReading
from layer3_reasoning.reason import analyze_vitals


def interpret_vitals(vitals: VitalSignsReading) -> str:
    result = analyze_vitals(vitals)

    findings = result["findings"]
    missing = result["missing_readings"]

    messages = []

    if findings:
        messages.append(" ".join(findings))

    if missing:
        messages.append(
            "Missing readings: " + ", ".join(missing) + "."
        )

    if not messages:
        return "Unable to interpret the available readings."

    return " ".join(messages)