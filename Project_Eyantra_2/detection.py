# import cv2


# image = cv2.imread("1.png")

# gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

# if gray is not None:
#     ret, thresh_image = cv2.threshold(gray,170,255,cv2.THRESH_BINARY_INV)
#     if ret:
#         cv2.imshow("thresh image",thresh_image)
#         edges= cv2.Canny(thresh_image,100,200)
#         cv2.imshow("ed",edges)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import cv2
# image = cv2.imread("1.png")

# gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

# _, thresh = cv2.threshold(gray,165,255,cv2.THRESH_BINARY)

# contours , hierarchy= cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)


# contour_imgv= image.copy()
# print(contours)
# cv2.drawContours(contour_imgv,contours,-1,(0,255,0),2)
# cv2.imshow("contours",contour_imgv)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
import numpy as np

# 1. Load the image
image = cv2.imread("1.png")
if image is None:
    print("Error: Could not load image.")
else:
    output_image = image.copy()

    # 2. Convert to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


    lower_bound = np.array([0, 0, 0])
    upper_bound = np.array([179, 50, 255])

    mask = cv2.inRange(hsv, lower_bound, upper_bound)

    # kernel = np.ones((5,5),np.uint8)
    # mask_cleaned = cv2.morphologyEx(mask,cv2.MORPH_OPEN,kernel)
    # mask_cleaned= cv2.morphologyEx(mask_cleaned,cv2.MORPH_CLOSE,kernel)
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    MIN_AREA = 17581
    MAX_AREA=500000
    for i ,c in enumerate(contours):
        area = cv2.contourArea(c)
        print(area)

        if area>MIN_AREA and area<MAX_AREA:
            cv2.drawContours(output_image,[c],-1,(0,255,0),2)
            x,y,w,h = cv2.boundingRect(c)
            cv2.putText(output_image,"Bad Fruit",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)
        else:
            cv2.drawContours(output_image, [c], -1, (0, 0, 255), 2)
        


cv2.imshow("cont",output_image)
cv2.imshow("mask",mask)
# cv2.imshow("mask_cleanred",mask_cleaned)
cv2.waitKey(0)
cv2.destroyAllWindows()

