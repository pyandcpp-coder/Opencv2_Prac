import cv2

image = cv2.imread("pan_card.jpg",cv2.IMREAD_GRAYSCALE )

edges = cv2.Canny(image,100,300)
cv2.imshow("canny",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
