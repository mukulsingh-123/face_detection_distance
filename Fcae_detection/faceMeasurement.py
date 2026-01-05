import cv2
import cvzone
from cvzone.FaceMeshModule import FaceMeshDetector

cap = cv2.VideoCapture(0) # 0 beacuse i have only  one camera
detector = FaceMeshDetector(maxFaces=1)

while True:
    success, img = cap.read()
    img, faces = detector.findFaceMesh(img, draw=False) # it return us with images and return up with faces

    if faces:
        face = faces[0]
        pointLeft = face[145] # Landmark near the left eye's inner corner
        pointRight = face[374] # Landmark near the right eye's inner corner
        
        # Drwaing
        # cv2.line(img, pointLeft, pointRight, (0, 200, 0), 3)
        # cv2.circle(img, pointLeft, 5, (255,0,255), cv2.FILLED)
        # cv2.circle(img, pointRight, 5, (255,0,255), cv2.FILLED)
        w,_ = detector.findDistance(pointLeft,pointRight)
        W = 6.3
        #finding focal length
        # d = 50
        # f = (w*d)/W
        # print(f)

        # Finding the distance
        f = 840
        d = (W*f)/w
        print(d)


        cvzone.putTextRect(img, f'Depth: {int(d)}cm', (face[10][0]-100, face[10][1]-100), scale = 2)

    cv2.imshow("Image", img)
    cv2.waitKey(1)