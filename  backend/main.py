import serial
import requests
import time
import sys


FIREBASE_URL = "https://YOUR-PROJECT-ID-default-rtdb.firebaseio.com/emg.json"
API_KEY = "YOUR_FIREBASE_API_KEY"

# For Tinkercad simulation (mock data)
USE_MOCK_DATA = True  # Set to False when using real hardware

if not USE_MOCK_DATA:
    # Real hardware setup
    ser = serial.Serial('/dev/cu.usbmodemXXXX', 9600)  # Replace with your port

while True:
    if USE_MOCK_DATA:
        # Generate mock EMG data (0-1023)
        emg_value = int(200 + 800 * (time.time() % 10)/10)  # Simulates wave pattern
    else:
        # Read from real hardware
        emg_value = int(ser.readline().decode().strip())
    
    print(f"Sending: {emg_value}")
    
    # Send to Firebase
    try:
        response = requests.patch(
            f"{FIREBASE_URL}?auth={API_KEY}",
            json={"value": emg_value, "timestamp": int(time.time())}
        )
        print(f"Firebase response: {response.status_code}")
    except Exception as e:
        print(f"Error sending to Firebase: {e}")
    
    time.sleep(1)  # Delay between readings




