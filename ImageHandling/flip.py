import cv2

image = cv2.imread("pan_card.jpg")

if image is not None:
    flipped_image = cv2.flip(image,-1) #0, 1 
    cv2.imshow("flipped",flipped_image)
    cv2.imshow("original",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not loaded")