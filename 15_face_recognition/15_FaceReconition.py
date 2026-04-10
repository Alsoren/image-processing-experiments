import cv2 as cv
import numpy as np

haar_cascade = cv.CascadeClassifier('Image Procress/haar_face.xml')
people = ['Ben Affleck', 'Jim Carrey', 'Keanu Reeves', 'Madison Beer']

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.read(r'Image Procress\15_face_recognition\face_trained.yml')

img = cv.imread(r'C:\Users\ASUS\Desktop\Programlama\Image Procress\images\faces\images.jpg')

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Person', gray)

# Detect the face in the image
faces_rect = haar_cascade.detectMultiScale(gray, 1.1, minNeighbors=14)

for (x,y,w,h) in faces_rect:
    faces_roi = gray[y:y+h, x:x+w]
    label, confidence = face_recognizer.predict(faces_roi)
    print(f'Label = {label} with a confidence of {confidence}')

    cv.putText(img, str(people[label]), (20, 20), cv.FONT_HERSHEY_COMPLEX, 1.0, (0,255,0), thickness=1)
    cv.rectangle(img, (x,y), (x+w, y+h), (0,255,0), thickness=2)

cv.imshow('Detected Image', img)
cv.waitKey(0)