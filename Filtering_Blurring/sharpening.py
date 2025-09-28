import cv2
import numpy as np

image = cv2.imread("pan_card.jpg")

sharpen_kernel = np.array([
    [0,-1,0],
    [-1,6,-1],
    [0,-1,0]
])
sharp = cv2.filter2D(image,-1,sharpen_kernel)

cv2.imshow("sharp", sharp)
cv2.waitKey(0)
cv2.destroyAllWindows()