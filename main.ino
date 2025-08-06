#define RELAY_PIN 10

void setup() {
  Serial.begin(9600);          // Start serial communication
  pinMode(RELAY_PIN, OUTPUT);  // Set relay pin as output
  digitalWrite(RELAY_PIN, HIGH); // Keep relay OFF initially (active-low logic)
}

void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();  // Remove newline or whitespace

    if (command == "ON") {
      digitalWrite(RELAY_PIN, LOW);  // Turn relay ON (active-low)
      Serial.println("Relay ON");
    } else if (command == "OFF") {
      digitalWrite(RELAY_PIN, HIGH); // Turn relay OFF
      Serial.println("Relay OFF");
    }
  }
}
