#include <Servo.h>
// Arduino IDE
Servo servoX, servoY;
int currentX = 90, currentY = 90; // start centered

void setup() {
  servoX.attach(9);
  servoY.attach(10);
  servoX.write(currentX);
  servoY.write(currentY);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    String data = Serial.readStringUntil('\n');
    int comma = data.indexOf(',');
    if (comma > 0) {
      int targetX = data.substring(0, comma).toInt();
      int targetY = data.substring(comma + 1).toInt();
      
      // Smooth move X
      while (currentX != targetX) {
        currentX += (currentX < targetX) ? 1 : -1;
        servoX.write(currentX);
        delay(15);
      }
      // Smooth move Y
      while (currentY != targetY) {
        currentY += (currentY < targetY) ? 1 : -1;
        servoY.write(currentY);
        delay(15);
      }
    }
  }
}
