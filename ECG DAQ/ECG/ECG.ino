#define ELECTRODE_POS 21
#define ELECTRODE_NEG 19
#define ECG_PIN 32
#define LED 5


#include <WiFi.h>
#include <HTTPClient.h>

#define VERBOSE 1

const char* ssid = "";
const char* password = "";


void setup() {
  Serial.begin(9600);

  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) { Serial.print("."); delay(500); }
  Serial.println("");Serial.println("Connected");

  delay(5000);

  //pinMode(ECG_PIN, INPUT);
  pinMode(ELECTRODE_POS, INPUT);
  pinMode(ELECTRODE_NEG, INPUT);
  pinMode(LED, OUTPUT);
}

void loop() {
  int ECG_Reading;
  if ((digitalRead(ELECTRODE_POS) == 1) || (digitalRead(ELECTRODE_NEG) == 1)) {
    if (VERBOSE)
      Serial.println("Electrodes Detected as Not Attached");
    digitalWrite(LED, HIGH);
  }
  else {
    // Patients ID to store details at on API
    const String patientName = "Patient_100715281";
    // Get the ECG analog reading
    ECG_Reading = analogRead(ECG_PIN);
  
    if(WiFi.status() == WL_CONNECTED) {
      HTTPClient http;
      // URL GET request - Out to API transmitting the patient name & the reading 
      String strOut = "http://192.168.0.18:8000/ecg/send?name=" + patientName + "&reading=" + ECG_Reading;

      http.begin(strOut); // API GET OUT
      http.GET();
      http.end();
    }
    // For plotting locally
    Serial.print("ECG:"); Serial.println(ECG_Reading);
  }
  // Perfect delay for my ESP
  //delay(20);
}
