
import cv2
import numpy as np

# Load the image
image = cv2.imread("3.png")
output_image = image.copy()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# --- DEBUG STEP 1: TUNE THIS VALUE ---
# Try changing this threshold value. Maybe 165 is not right. Try 150, 180, or 200.
# The goal is to make the fruits solid white and everything else black in the next step.
THRESHOLD_VALUE = 175
_, thresh = cv2.threshold(gray, THRESHOLD_VALUE, 255, cv2.THRESH_BINARY_INV)

# --- DEBUG STEP 2: VISUALIZE THE THRESHOLD ---
# We MUST look at this image. Are the fruits solid white blobs?
# If not, the THRESHOLD_VALUE above needs to be changed.
cv2.imshow("Threshold Image (Check this first!)", thresh)


# Find all contours in the thresholded image
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

print("--- CONTOUR AREA DIAGNOSTICS ---")
print(f"Found {len(contours)} total contours.")

# --- DEBUG STEP 3: CHOOSE THE RIGHT AREA THRESHOLD ---
# Based on the printed output below, pick a value that separates fruit from noise.
# I'm setting it to 500 for now, but the printed values will tell us the real number to use.
MIN_AREA = 100
MAX_AREA=1000
# Loop through each contour
for i, c in enumerate(contours):
    # Calculate the area
    area = cv2.contourArea(c)
    
    # --- DEBUG STEP 4: PRINT EVERY AREA ---
    # This will show us the size of every contour found.
    print(f"Contour #{i+1} Area: {area}")
    
    # Check if the area is large enough to be a fruit
    if area > MIN_AREA and area<MAX_AREA:
        # If it's large, draw it in GREEN (Accepted)
        cv2.drawContours(output_image, [c], -1, (0, 255, 0), 2)
        x, y, w, h = cv2.boundingRect(c)
        cv2.putText(output_image, "Bad Fruit", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    else:
        # If it's too small, draw it in RED (Rejected)
        cv2.drawContours(output_image, [c], -1, (0, 0, 255), 2)

print("------------------------------------")
print(f"Contours in GREEN are > {MIN_AREA} area.")
print(f"Contours in RED are <= {MIN_AREA} area.")

# Show the final image with all contours colored
cv2.imshow("Debugging Output", output_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

