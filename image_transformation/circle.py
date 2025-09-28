import cv2

image = cv2.imread("pan_card.jpg")

if image is not None:
    cv2.circle(image,(3050,3050),500,(255,0,0),-1)
    cv2.imshow("circle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("hell")