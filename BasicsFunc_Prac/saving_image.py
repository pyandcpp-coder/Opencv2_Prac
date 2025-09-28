import cv2

image = cv2.imread("pan_card.jpg")
if image is not None:
    success = cv2.imwrite("output_python.jpg",image)
    if success:
        print("image saved successfully")
    else:
        print("failed")
else:
    print("cannot load:)")