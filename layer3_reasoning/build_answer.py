from datetime import datetime

from shared.schema import VitalSignsReading, ReasoningAnswer
from layer3_reasoning.reason import analyze_vitals
from layer3_reasoning.confidence import assess_confidence


def build_reasoning_answer(vitals: VitalSignsReading) -> ReasoningAnswer:
    analysis = analyze_vitals(vitals)
    confidence = assess_confidence(vitals)

    findings = analysis["findings"]
    missing = analysis["missing_readings"]

    abnormal_findings = [
        finding for finding in findings
        if finding != "No abnormal vital sign detected."
    ]

    if abnormal_findings:
        if len(abnormal_findings) >= 2:
            answer_text = (
                "Multiple abnormal vital signs detected: "
                + " ".join(abnormal_findings)
            )
        else:
            answer_text = abnormal_findings[0]
    else:
        answer_text = "No abnormal vital sign detected by configured rules."

    if missing:
        answer_text += (
            " Missing readings: " + ", ".join(missing) + "."
        )

    if confidence["is_uncertain"]:
        answer_text += (
            " Please verify the readings because the result is uncertain."
        )

    return ReasoningAnswer(
        answer_text=answer_text,
        confidence=confidence["confidence"],
        is_uncertain=confidence["is_uncertain"],
        supporting_data=analysis["vital_signs"],
        timestamp=datetime.now(),
    )


if __name__ == "__main__":
    test_vitals = VitalSignsReading(
        heart_rate=112.0,
        spo2=91.0,
        blood_pressure_sys=120.0,
        blood_pressure_dia=80.0,
        resp_rate=22.0,
        timestamp=datetime.now(),
        source_confidence=0.90,
    )

    result = build_reasoning_answer(test_vitals)

    print("[Layer 3.4] Structured reasoning answer")
    print("Answer:", result.answer_text)
    print("Confidence:", result.confidence)
    print("Uncertain:", result.is_uncertain)
    print("Supporting data:", result.supporting_data)
