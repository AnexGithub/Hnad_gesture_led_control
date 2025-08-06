# Hand Gesture Controlled AC LED Bulb using Arduino and OpenCV

This project allows you to control an **AC LED bulb** using **hand gestures** detected via a **laptop camera** with **OpenCV** and a **relay module** connected to an **Arduino Uno**. It is an interactive system using gesture recognition to turn an AC bulb **ON** or **OFF** without any physical contact.

---

##Components Used

- **Arduino Uno** board  
- **5V Relay Module**  
- **AC LED Bulb**  
- **Laptop with Camera (for gesture detection)**  
- **OpenCV (Python)**  
- **USB Cable**  
- **Jumper Wires**  
- **Resistor + LED (optional for relay testing)**  
- **AC socket + wiring**

---

##How It Works

1. The laptop camera captures hand gestures in real-time.
2. Using OpenCV, specific gestures (like 1 finger for ON, 0 fingers for OFF) are detected.
3. Based on the gesture, a signal is sent via **serial communication** to the Arduino Uno.
4. Arduino controls the **relay module** to switch the **AC LED bulb** ON or OFF accordingly.

---

## Gesture Detection (Python + OpenCV)

Make sure Python and OpenCV are installed. You can install dependencies using:

```bash
pip install opencv-python mediapipe pyserial
