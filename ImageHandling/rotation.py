import cv2

image = cv2.imread("pan_card.jpg")
(h,w) = image.shape[:2]
center= (w//2,h//2)

if image is not None:
    M = cv2.getRotationMatrix2D(center,90,1.0)
    print(M)
    rotated_image = cv2.warpAffine(image,M,(w,h))
    cv2.imshow("Orig",image)
    cv2.imshow("Rotated Image",rotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not loaded")