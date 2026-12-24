
from datetime import datetime

from shared.schema import VitalSignsReading
from layer3_reasoning.reason import analyze_vitals
from layer3_reasoning.interpret import interpret_vitals
from layer3_reasoning.confidence import assess_confidence
from layer3_reasoning.build_answer import build_reasoning_answer


def test_layer3():
    vitals = VitalSignsReading(
        heart_rate=112.0,
        spo2=91.0,
        blood_pressure_sys=120.0,
        blood_pressure_dia=80.0,
        resp_rate=22.0,
        timestamp=datetime.now(),
        source_confidence=0.90,
    )

    reasoning = analyze_vitals(vitals)
    interpretation = interpret_vitals(vitals)
    confidence = assess_confidence(vitals)
    answer = build_reasoning_answer(vitals)

    print("LAYER 3 INTEGRATION TEST")
    print("-----------------------")
    print("Findings:", reasoning["findings"])
    print("Interpretation:", interpretation)
    print("Confidence:", confidence)
    print("Final Answer:", answer.answer_text)
    print("Supporting Data:", answer.supporting_data)

    assert len(reasoning["findings"]) >= 1
    assert interpretation is not None
    assert confidence["level"] == "HIGH"
    assert answer.answer_text is not None

    print("\nLAYER 3 INTEGRATION TEST PASSED!")


if __name__ == "__main__":
    test_layer3()
