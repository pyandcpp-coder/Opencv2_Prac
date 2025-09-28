import cv2

image = cv2.imread("pan_card.jpg")

blurred = cv2.medianBlur(image,21)
cv2.imshow("blur",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()