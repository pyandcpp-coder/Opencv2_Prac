import cv2

image = cv2.imread('pan_card.jpg')

blurred = cv2.GaussianBlur(image,(51,51),0)

cv2.imshow("orig",image)
cv2.imshow("blur",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()