import cv2
image_path = str(input("Plese enter the image name that you want grayscale version of: "))
image_name = cv2.imread(image_path)
if image_name is not None:
    print("1) Just want to see the grayscale version")
    print("2) Want to see and save grayscale version")
    print("3) Just want to save the grayscale version")
    view_option = int(input("Which option would you like to go with (Enter 1 or 2 or 3): "))
    gray = cv2.cvtColor(image_name,cv2.COLOR_BGR2GRAY)

    if(view_option==1):
        cv2.imshow("Option 1",gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif(view_option==2):
        name= str(input("enter the name with which you want your grayscale image to be saved: "))
        cv2.imshow("Option 2: Display",gray)
        cv2.imwrite(name,gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif(view_option==3):
        name= str(input("enter the name with which you want your grayscale image to be saved: "))
        cv2.imwrite(name,gray)
    else:
        print("Error please select a valid option")
else:
    print("error to load image")


    