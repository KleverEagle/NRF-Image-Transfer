import serial

ser = serial.Serial("COM7",115200)

buffer = b""

print("Searching for JPEG header...")

while True:
    buffer += ser.read(1)

    if buffer[-3:] == b'\xff\xd8\xff':
        print("JPEG header found")
        break

data = buffer[-3:] + ser.read(710-3)

with open("received.jpg","wb") as f:
    f.write(data)

print("Image saved")
