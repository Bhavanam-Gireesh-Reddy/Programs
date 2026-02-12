import cv2
import numpy as np

# Load images
image_no_gun = cv2.imread('/content/image_no_gun.png')
extracted_gun = cv2.imread('/content/object.png', cv2.IMREAD_UNCHANGED)  # Load with alpha if present

# Define a single bounding box that encloses all removed regions
x_min = min(263, 27, 25)
y_min = min(145, 31, 9)
x_max = max(263 + 84, 27 + 336, 25 + 82)
y_max = max(145 + 109, 31 + 112, 9 + 20)

# Compute width and height of the bounding box
w = x_max - x_min
h = y_max - y_min

# Resize the gun image to fit inside the bounding box
resized_gun = cv2.resize(extracted_gun, (w, h))

# Handle transparency (Check if extracted gun has 4 channels)
if resized_gun.shape[2] == 4:
    gun_rgb = resized_gun[:, :, :3]  # Extract RGB channels
    gun_alpha = resized_gun[:, :, 3]  # Extract alpha channel

    # Convert the alpha mask to binary
    _, mask = cv2.threshold(gun_alpha, 1, 255, cv2.THRESH_BINARY)
else:
    gun_rgb = resized_gun
    gun_gray = cv2.cvtColor(gun_rgb, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gun_gray, 1, 255, cv2.THRESH_BINARY)

# Invert mask
mask_inv = cv2.bitwise_not(mask)

# Extract only the gun portion
gun_fg = cv2.bitwise_and(gun_rgb, gun_rgb, mask=mask)

# Overlay only the gun onto the original image at the exact removed region
image_no_gun[y_min:y_min+h, x_min:x_min+w] = cv2.bitwise_and(image_no_gun[y_min:y_min+h, x_min:x_min+w], image_no_gun[y_min:y_min+h, x_min:x_min+w], mask=mask_inv)
image_no_gun[y_min:y_min+h, x_min:x_min+w] += gun_fg

# Save final image
cv2.imwrite('image_with_gun_restored_fixed1.png', image_no_gun)