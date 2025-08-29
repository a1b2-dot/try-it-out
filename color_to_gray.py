import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Step 1: Open the cartoon image
img = Image.open("image2.jpg")
img_array = np.array(img)

# Step 2: Handle alpha channel (RGBA)
if img_array.shape[-1] == 4:
    img_array = img_array[:, :, :3]

# Step 3: Convert to grayscale
R, G, B = img_array[:,:,0], img_array[:,:,1], img_array[:,:,2]
gray_array = (0.299 * R + 0.587 * G + 0.114 * B).astype(np.uint8)

# Step 4: Display both
plt.figure(figsize=(8,4))
plt.subplot(1,2,1)
plt.title("Original Cartoon")
plt.imshow(img_array)

plt.subplot(1,2,2)
plt.title("Grayscale Cartoon")
plt.imshow(gray_array, cmap='gray')
plt.show()

# Optional: Save grayscale cartoon
Image.fromarray(gray_array).save("cartoon_grayscale.jpg")
