
from datetime import datetime

from shared.schema import VitalSignsReading
from layer3_reasoning.build_answer import build_reasoning_answer
from layer4_voice.speak import speak_answer


def test_voice_integration():

    vitals = VitalSignsReading(
        heart_rate=112.0,
        spo2=91.0,
        blood_pressure_sys=120.0,
        blood_pressure_dia=80.0,
        resp_rate=22.0,
        timestamp=datetime.now(),
        source_confidence=0.90,
    )

    # Generate reasoning answer
    reasoning_answer = build_reasoning_answer(vitals)

    print("[Layer 4.3] Reasoning answer:")
    print(reasoning_answer.answer_text)

    # Convert reasoning answer into speech
    audio_path = speak_answer(reasoning_answer.answer_text)

    print("\nVoice generation successful!")
    print("Audio file:", audio_path)


if __name__ == "__main__":
    test_voice_integration()

