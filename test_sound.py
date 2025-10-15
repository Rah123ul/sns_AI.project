import sys
import json
import soundfile as sf
from vosk import Model, KaldiRecognizer

# Load model (adjust path to your unzipped model folder)
model = Model("vosk-model-small-en-us-0.15")
rec = KaldiRecognizer(model, 16000)

# Open your pre-recorded audio file
audio_file = "command.wav"
wf, samplerate = sf.read(audio_file, dtype='int16')

# Feed audio to recognizer
for i in range(0, len(wf), 4000):
    data = wf[i:i+4000].tobytes()
    if rec.AcceptWaveform(data):
        result = json.loads(rec.Result())
        text = result.get("text", "")
        if text:
            print("Recognized:", text)
            # 🔑 Keyword detection
            if "light" in text.lower():
                print("✅ Keyword detected: LIGHT")
            if "rotate" in text.lower():
                print("✅ Keyword detected: ROTATE")

# Final flush
final = json.loads(rec.FinalResult())
print("Final:", final.get("text", ""))
