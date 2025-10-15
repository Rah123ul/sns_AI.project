import sounddevice as sd
import queue, json, serial
from vosk import Model, KaldiRecognizer

###########################################
## pip install vosk sounddevice pyserial ##
## Download vosk-model-small-en-us-0.15/ ##
###########################################

# Serial connection to Arduino (change COM3 to your port, or '/dev/ttyUSB0' on Linux)
arduino = serial.Serial('COM3', 9600, timeout=1)

# Load small Vosk model
model = Model("vosk-model-small-en-us-0.15")

# Limit recognition vocabulary for faster/more accurate detection
recognizer = KaldiRecognizer(model, 16000, '["introduction", "method", "results", "conclusion","Diagram1","Diagram2"]')

# Mapping poster zones → servo angles
zones = {
    "introduction": (30, 60),
    "method": (50, 40),
    "results": (70, 20),
    "conclusion": (90, 45),
    "Diagram1" : (45,72)
}

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

# Start audio stream
with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("🎙 Speak now...")

    while True:
        data = q.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "").lower().strip()
            print("Recognized:", text)

            if text in zones:
                pan, tilt = zones[text]
                command = f"{pan},{tilt}\n"
                print("→ Sending to Arduino:", command)
                arduino.write(command.encode())
