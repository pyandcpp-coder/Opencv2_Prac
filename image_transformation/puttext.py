import cv2

# cv2.putText(img,text,org,font,fontScale,color,thickness)

image = cv2.imread("pan_card.jpg")
if image is not None:
    cv2.putText(image,"Bunty",(1000,1000),cv2.FONT_HERSHEY_COMPLEX,10,(0,0,255),2)
    cv2.imshow("font",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("none")