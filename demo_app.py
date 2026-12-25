
from datetime import datetime
from pathlib import Path

from layer1_eye.capture import get_frame
from layer1_eye.detect_screen import detect_screen
from layer1_eye.read_vitals import read_screen

from layer2_ear.process_query import process_query
from layer2_ear.transcribe import transcribe_audio

from layer4_voice.speak import speak_answer

import cv2


BASE_DIR = Path(__file__).resolve().parent
SCREEN_IMAGE = BASE_DIR / "layer1_eye" / "detected_screen.png"
AUDIO_FILE = BASE_DIR / "layer2_ear" / "test_audio" / "whisper_test.mp3"


def run_demo():

    print("=" * 55)
    print("VOICE INTEGRATION IN PATIENT MONITORS USING AI")
    print("=" * 55)

    # STEP 1: Capture monitor image
    print("\n[Step 1] Capturing patient monitor image...")

    frame = get_frame()

    capture_path = BASE_DIR / "layer1_eye" / "last_capture.png"
    cv2.imwrite(str(capture_path), frame)

    # STEP 2: Detect monitor screen
    print("\n[Step 2] Detecting monitor screen...")

    screen, coordinates = detect_screen(frame)

    cv2.imwrite(str(SCREEN_IMAGE), screen)

    # STEP 3: Read vital signs using OCR
    print("\n[Step 3] Reading vital signs...")

    vitals = read_screen(SCREEN_IMAGE)

    print("\nVital Signs:")
    print("Heart Rate:", vitals.heart_rate)
    print("SpO2:", vitals.spo2)
    print("Blood Pressure:",
          vitals.blood_pressure_sys,
          "/",
          vitals.blood_pressure_dia)
    print("Respiratory Rate:", vitals.resp_rate)

    # STEP 4: Get clinician query
    print("\n[Step 4] Getting clinician query...")

    if AUDIO_FILE.exists():
        query = transcribe_audio(AUDIO_FILE)
    else:
        query = input("Enter your question: ")

    if not query.strip():
        query = input("Please enter your question: ")

    print("\nClinician Query:", query)

    # STEP 5: Process query and reasoning
    print("\n[Step 5] Processing query and reasoning...")

    answer = process_query(query, vitals)

    print("\nFinal Answer:")
    print(answer)

    # STEP 6: Generate spoken response
    print("\n[Step 6] Generating voice response...")

    audio_path = speak_answer(answer)

    print("\nVoice response saved at:", audio_path)

    print("\n" + "=" * 55)
    print("DEMO APPLICATION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    run_demo()
