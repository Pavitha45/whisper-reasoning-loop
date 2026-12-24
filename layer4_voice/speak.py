
from gtts import gTTS
from pathlib import Path


def speak_answer(answer_text: str) -> str:
    """Convert a reasoning answer into an MP3 voice response."""

    if not answer_text or not answer_text.strip():
        raise ValueError("Answer text cannot be empty.")

    output_folder = Path("layer4_voice/audio")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "reasoning_response.mp3"

    speech = gTTS(
        text=answer_text,
        lang="en",
        slow=False
    )

    speech.save(str(output_file))

    return str(output_file)


if __name__ == "__main__":
    sample_answer = (
        "Multiple abnormal vital signs detected. "
        "Heart rate is elevated. Oxygen saturation is low."
    )

    audio_path = speak_answer(sample_answer)

    print("[Layer 4.1] Speech generation successful.")
    print("Audio saved at:", audio_path)
