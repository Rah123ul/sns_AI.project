import serial
import json

arduino = serial.Serial('COM3', 9600, timeout=1)

zones = ["introduction", "method", "results", "conclusion"]
calibration = {}

def move_servo(x, y):
    command = f"{x},{y}\n"
    arduino.write(command.encode())
    print("Moved to:", command.strip())

print("Calibration started.")
print("Use format: x,y (e.g., 45,60) to move servo")
print("Type 'save' when aligned, 'next' for next zone, 'done' to finish.\n")

for zone in zones:
    print(f"Calibrating {zone.upper()}...")
    while True:
        user_input = input("Enter angles or command: ")
        
        if "," in user_input:
            x, y = map(int, user_input.split(","))
            move_servo(x, y)
        
        elif user_input == "save":
            calibration[zone] = [x, y]
            print(f"Saved {zone}: {x},{y}")
        
        elif user_input == "next":
            break
        
        elif user_input == "done":
            break

# Save calibration to JSON
with open("calibration.json", "w") as f:
    json.dump(calibration, f)

print("Calibration complete. Saved to calibration.json")
