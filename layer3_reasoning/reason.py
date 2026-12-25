
from shared.schema import VitalSignsReading


def analyze_vitals(vitals: VitalSignsReading) -> dict:
    findings = []
    missing_readings = []

    # Heart rate assessment
    if vitals.heart_rate is None:
        missing_readings.append("Heart rate")
    elif vitals.heart_rate > 100:
        findings.append("Heart rate is elevated.")
    elif vitals.heart_rate < 60:
        findings.append("Heart rate is low.")

    # SpO2 assessment
    if vitals.spo2 is None:
        missing_readings.append("SpO2")
    elif vitals.spo2 < 92:
        findings.append("SpO2 is low.")

    # Respiratory rate assessment
    if vitals.resp_rate is None:
        missing_readings.append("Respiratory rate")
    elif vitals.resp_rate > 20:
        findings.append("Respiratory rate is elevated.")

    # Blood pressure is recorded but not clinically assessed yet.
    if vitals.blood_pressure_sys is None or vitals.blood_pressure_dia is None:
        missing_readings.append("Blood pressure")

    if not findings and not missing_readings:
        findings.append("No abnormal vital sign detected.")

    return {
        "findings": findings,
        "missing_readings": missing_readings,
        "vital_signs": {
            "heart_rate": vitals.heart_rate,
            "spo2": vitals.spo2,
            "blood_pressure": (
                vitals.blood_pressure_sys,
                vitals.blood_pressure_dia,
            ),
            "respiratory_rate": vitals.resp_rate,
        },
    }


if __name__ == "__main__":
    from datetime import datetime

    test_vitals = VitalSignsReading(
        heart_rate=112.0,
        spo2=91.0,
        blood_pressure_sys=120.0,
        blood_pressure_dia=80.0,
        resp_rate=22.0,
        timestamp=datetime.now(),
        source_confidence=0.90,
    )

    result = analyze_vitals(test_vitals)

    print("[Layer 3.1] Vital reasoning test")
    print("Findings:", result["findings"])
    print("Missing readings:", result["missing_readings"])
