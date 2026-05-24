import cv2
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

Tk().withdraw()

print("Select image...")
file_path = askopenfilename(
    title="Select Brain Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")]
)

if not file_path:
    print("No file selected.")
    exit()

img = cv2.imread(file_path, 0)

if img is None:
    print("Error loading image.")
    exit()

# Resize to 64x64
img_resized = cv2.resize(img, (64, 64))

# Binary threshold
_, binary = cv2.threshold(img_resized, 128, 1, cv2.THRESH_BINARY)

output_file = os.path.join(os.path.dirname(file_path), "binary_matrix64.txt")

with open(output_file, "w") as f:
    for row in binary:
        line = ''.join(str(int(pixel)) for pixel in row)
        f.write(line + "\n")

print("Saved as:", output_file)
print("64x64 matrix created.")
