import cv2

image = cv2.imread("pan_card.jpg")
pt1 = (300,2400)
pt2 = (3000,4000)
thickness = 50
blue=(0,0,255)
if image is not None:
    a =cv2.rectangle(image,pt1,pt2,blue,thickness)
    cv2.imshow("Rectangle",a)
    cv2.imwrite("Rectangle_image.jpg",a)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found")