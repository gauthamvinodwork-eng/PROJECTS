import cv2
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os
import numpy as np

# Hide Tkinter window
Tk().withdraw()

print("Select image...")
file_path = askopenfilename(
    title="Select Brain Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")]
)

if not file_path:
    print("No file selected.")
    exit()

# Load grayscale image
img = cv2.imread(file_path, 0)

if img is None:
    print("Error loading image.")
    exit()

# Resize to 1080x1080
img_resized = cv2.resize(img, (1080, 1080))

# Convert to binary (0 and 1)
_, binary = cv2.threshold(img_resized, 128, 1, cv2.THRESH_BINARY)

height, width = binary.shape

# Split image
left = binary[:, :width//2]
right = binary[:, width//2:]

# Count pixels
left_ones = np.sum(left == 1)
left_zeros = np.sum(left == 0)

right_ones = np.sum(right == 1)
right_zeros = np.sum(right == 0)

# Create single-line output (ONLY VALUES)
output_line = f"{left_ones},{left_zeros},{right_ones},{right_zeros}"

# Save file
output_file = os.path.join(os.path.dirname(file_path), "4point.txt")

with open(output_file, "w") as f:
    f.write(output_line)

print("Saved as:", output_file)
print(output_line)