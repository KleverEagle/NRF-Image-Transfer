with open("test_small.jpg","rb") as f:
    data = f.read()

with open("image_data.h","w") as out:

    out.write("#ifndef IMAGE_DATA_H\n")
    out.write("#define IMAGE_DATA_H\n\n")

    out.write("const unsigned char image_data[] = {\n")

    for i, b in enumerate(data):

        out.write(str(b))

        if i < len(data)-1:
            out.write(",")

        if i % 20 == 19:
            out.write("\n")

    out.write("\n};\n\n")

    out.write(f"const unsigned int image_size = {len(data)};\n")

    out.write("\n#endif\n")

print("Done.")
print("Image size:", len(data), "bytes")
