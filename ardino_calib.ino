#include <Servo.h>
// Arduino IDE
Servo servoX, servoY;
int currentX = 90, currentY = 90;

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
      currentX = targetX;
      currentY = targetY;
      servoX.write(currentX);
      servoY.write(currentY);
    }
    else if (data.startsWith("get")) {
      Serial.print(currentX);
      Serial.print(",");
      Serial.println(currentY);
    }
  }
}
