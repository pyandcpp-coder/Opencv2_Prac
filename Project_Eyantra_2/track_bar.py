import cv2
import numpy as np

def nothing(x):
    # This is a dummy callback function required by the trackbar creation. It does nothing.
    pass

# Load the image
image = cv2.imread("2.png")
if image is None:
    print("Error: Could not load image. Make sure the file path is correct.")
else:
    # Convert the BGR image to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Create a window to hold all the trackbars
    cv2.namedWindow("Trackbars")
    cv2.resizeWindow("Trackbars", 400, 300)

    # Create trackbars for lower and upper HSV bounds
    # Hue range is 0-179, Saturation and Value are 0-255
    cv2.createTrackbar("L - H", "Trackbars", 0, 179, nothing)
    cv2.createTrackbar("U - H", "Trackbars", 179, 179, nothing)
    cv2.createTrackbar("L - S", "Trackbars", 0, 255, nothing)
    cv2.createTrackbar("U - S", "Trackbars", 255, 255, nothing)
    cv2.createTrackbar("L - V", "Trackbars", 0, 255, nothing)
    cv2.createTrackbar("U - V", "Trackbars", 255, 255, nothing)

    # Give the sliders a good starting position for detecting white
    cv2.setTrackbarPos("U - S", "Trackbars", 50)
    cv2.setTrackbarPos("L - V", "Trackbars", 170)

    while True:
        # Create a copy of the original image to draw on
        result_image = image.copy()

        # Get the current positions of all six trackbars
        l_h = cv2.getTrackbarPos("L - H", "Trackbars")
        u_h = cv2.getTrackbarPos("U - H", "Trackbars")
        l_s = cv2.getTrackbarPos("L - S", "Trackbars")
        u_s = cv2.getTrackbarPos("U - S", "Trackbars")
        l_v = cv2.getTrackbarPos("L - V", "Trackbars")
        u_v = cv2.getTrackbarPos("U - V", "Trackbars")

        # Create numpy arrays for the lower and upper bounds
        lower_bound = np.array([l_h, l_s, l_v])
        upper_bound = np.array([u_h, u_s, u_v])

        # Create the mask based on the current slider values
        mask = cv2.inRange(hsv, lower_bound, upper_bound)
        
        # Optional: Apply some morphological operations to clean up the mask
        # This removes small white specks (noise)
        kernel = np.ones((5,5), np.uint8)
        mask_cleaned = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask_cleaned = cv2.morphologyEx(mask_cleaned, cv2.MORPH_CLOSE, kernel)

        # Find contours on the cleaned mask
        contours, _ = cv2.findContours(mask_cleaned, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw a bounding box around the largest contour found
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            # We can add a simple area check to avoid detecting tiny noise
            if cv2.contourArea(largest_contour) < 500:
                x, y, w, h = cv2.boundingRect(largest_contour)
                cv2.rectangle(result_image, (x, y), (x + w, y + h), (255, 0, 0), 2)
                cv2.putText(result_image, "Detected", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        # Display the mask and the final result
        cv2.imshow("Original", image)
        cv2.imshow("Mask", mask_cleaned)
        cv2.imshow("Result", result_image)

        # Wait for a key press and check if it's 'q'
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            # Print the final calibrated values before exiting
            print(f"\nFinal HSV values:")
            print(f"lower_bound = np.array([{l_h}, {l_s}, {l_v}])")
            print(f"upper_bound = np.array([{u_h}, {u_s}, {u_v}])")
            break

    # Clean up and close all windows
    cv2.destroyAllWindows()
