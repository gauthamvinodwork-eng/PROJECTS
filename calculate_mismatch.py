import cv2
import numpy as np
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Hide tkinter root window
Tk().withdraw()

print("Select an image file...")
file_path = askopenfilename(
    title="Select Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")]
)

if not file_path:
    print("No file selected.")
    exit()

print("Image selected:", file_path)

# Load image in grayscale
img = cv2.imread(file_path, 0)

if img is None:
    print("Error loading image.")
    exit()

# Resize to 128x128
img_resized = cv2.resize(img, (128, 128))

# Convert to binary (threshold at 128)
_, binary = cv2.threshold(img_resized, 128, 1, cv2.THRESH_BINARY)

mismatch = 0
total = 0

# Compare left and right halves
for row in range(128):
    for col in range(64):
        left = binary[row, col]
        right = binary[row, 127 - col]

        total += 1
        if left != right:
            mismatch += 1

print("\nTotal comparisons:", total)
print("Mismatch count:", mismatch)

symmetry_percentage = ((total - mismatch) / total) * 100
print("Symmetry Percentage: {:.2f}%".format(symmetry_percentage))
