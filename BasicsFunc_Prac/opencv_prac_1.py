import cv2 
 
image = cv2.imread("pan_card.jpg")

if image is not None:
    h,w,c = image.shape
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("original",image)
    cv2.imshow("grayscale",gray)
    cv2.waitKey(0) # wait for a key
    cv2.destroyAllWindows() # close the window

else: 
    print("image  not loaded")

