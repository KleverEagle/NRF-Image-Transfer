import serial

PORT = "COM7"        # change to your ESP32 port
BAUD = 921600        # match ESP32 serial speed
IMAGE_SIZE = 390283   # same size used in ESP32

ser = serial.Serial(PORT, BAUD)

print("Waiting for image data...")

data = ser.read(IMAGE_SIZE)
print(data)

print("Received", len(data), "bytes")

with open("received.jpg", "wb") as f:
    f.write(data)

print("Image saved as received.jpg")

ser.close()
