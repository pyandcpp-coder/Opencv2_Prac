import cv2

image = cv2.imread("pan_card.jpg")

if image is None:
    print("image not found")
else :
    print("image loaded")

    resized = cv2.resize(image,(300,300))
    cropped = image[2000:4000,200:3500]
    cv2.imshow("Original Image",image)
    cv2.imshow("Resized Image",resized)
    cv2.imshow("cropped image",cropped)
    # cv2.imwrite("resized_output.png",resized)
    

    cv2.waitKey(0)
    cv2.destroyAllWindows()
 