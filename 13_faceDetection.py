import cv2 as cv

img = cv.imread('Image Procress/images/faces/group3.jpg')
gray =cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Face', gray)

haar_cascade = cv.CascadeClassifier('Image Procress/haar_face.xml')
faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
print(f'Number of faces found = {len(faces_rect)}')

for (x,y,w,h) in faces_rect:
    cv.rectangle(img, (x,y), (x+w, y+h), (0,255,00), thickness=2)

cv.imshow('Face', img)

cv.waitKey(0)