import cv2

image = cv2.imread("pan_card.jpg")
pt1 = (300,3000)
pt2 = (1000,2000)
color= (255,0,0)
thickness= 10
if image is not None:
    cv2.line(image,pt1,pt2,color,thickness)
    cv2.imshow("image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()