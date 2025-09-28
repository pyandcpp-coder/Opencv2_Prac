import numpy as np
import cv2

image = cv2.imread("shapes.png")

gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

_ , thresh = cv2.threshold(gray,250,255,cv2.THRESH_BINARY)

## find contour 
contours , hierarchy = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

for contour in contours:
    approx = cv2.approxPolyDP(contour,0.01*cv2.arcLength(contour,True),True)
    corners = len(approx)

    if corners == 3:
        shape_name="traingle"
    elif corners == 4:
        shape_name="Rectangle"
    elif corners == 5:
        shape_name="Pentagon"
    elif corners>5:
        shape_name="Circle"
    else:
        shape_name="unknown"

    cv2.drawContours(image,[approx],0   ,(0,255,0),10) #  outlin
    x = approx.ravel()[0] # ravel converts multi-dimensional array into 1D array 
    y = approx.ravel()[1]-10
    cv2.putText(image,shape_name,(x,y),cv2.FONT_HERSHEY_COMPLEX,0.6,255,2)

cv2.imshow("contour",image)
cv2.imshow("thresh",thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()