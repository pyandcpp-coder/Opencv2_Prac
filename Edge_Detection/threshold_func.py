import cv2

img = cv2.imread("pan_card.jpg")

ret, thresh_img = cv2.threshold(img,150,255,cv2.THRESH_BINARY)

cv2.imshow("thresh",thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


#