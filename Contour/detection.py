import cv2

eye_cascade = cv2.CascadeClassifier("haarcascade_eye.xml")
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier("haarcascade_smile.xml")


cap = cv2.VideoCapture(0)

while True:
    ret,frame= cap.read()
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray,1.1,5)
    """
    detectMultiScale() -- scan and detect
    1.1 - is the scale factor --- Why -? kitna zoom krna h dhundne ko 
    5 - minNeighbours  kitne zyda strong proof chahiye before conforming ,, jb 5 test pass kr chuka ho tbhi ha bolo 
    """
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        """
        iss loop mei joh joh face find kiya h open cv nei hum usse go through kr rahe h then
        eg face = [
        (100,150,80,80) face1
        (250,120,90,90) face2
        ]
        x --> how far from left
        y --> how far from top
        w --> width of face
        h --> height of face 
        """
        roi_gray=gray[y:y+h,x:x+w]
        roi_color = frame[y:y+h,x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray,1.1,10)
        if len(eyes)>0:
            cv2.putText(frame,"Eyes Detected",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.6,(0,255,0),2)
        smile = smile_cascade.detectMultiScale(roi_gray,1.6,20)
        if len(smile)>0:
            cv2.putText(frame,"Smile detecrted",(x,y-10),cv2.FONT_HERSHEY_COMPLEX,0.6,255,2)

    cv2.imshow("Smart detection",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()