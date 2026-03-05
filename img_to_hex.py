with open("received.jpg", "rb") as f:
    data = f.read()

# print first bytes for quick check
print("First 64 bytes:")
print(data[:64].hex())

# full formatted hex dump
for i in range(0, len(data), 16):
    chunk = data[i:i+16]
    hex_values = " ".join(f"{b:02X}" for b in chunk)
    print(f"{i:06X}: {hex_values}")
