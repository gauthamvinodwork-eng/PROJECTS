import cv2
import numpy as np
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

# Hide main tkinter window
Tk().withdraw()

print("Select an image file...")
file_path = askopenfilename(
    title="Select Brain Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")]
)

if not file_path:
    print("No file selected. Exiting.")
    exit()

print("Image selected:", file_path)

# Load image in grayscale
img = cv2.imread(file_path, 0)

if img is None:
    print("Error loading image.")
    exit()

# Resize to 128x128
img_resized = cv2.resize(img, (128, 128))

# Convert to binary (threshold)
_, binary = cv2.threshold(img_resized, 128, 1, cv2.THRESH_BINARY)

# Flatten to single line
binary_flat = binary.flatten()

# Convert to single continuous string
binary_string = ''.join(str(int(pixel)) for pixel in binary_flat)

# Create output filename
output_file = os.path.join(os.path.dirname(file_path), "binary_stream.txt")

# Save as single line
with open(output_file, "w") as f:
    f.write(binary_string)

print("Binary stream saved as:", output_file)
print("Total bits:", len(binary_string))
print("Done.")
