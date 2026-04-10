import os
import cv2 as cv
import numpy as np

people = ['Ben Affleck', 'Jim Carrey', 'Keanu Reeves', 'Madison Beer']
DIR = r'C:\Users\ASUS\Desktop\Programlama\Image Procress\images\faces\Celebrities'

haar_cascade = cv.CascadeClassifier('Image Procress/haar_face.xml')
features = []
labels = []

# Verileri oluşturdu

def create_train():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path,img)

            img_array = cv.imread(img_path)
            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)

            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6)

            for (x,y,w,h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w]
                features.append(faces_roi)
                labels.append(label)

create_train()
print('------ Training done ------')
print("Toplam features:", len(features), "Toplam labels:", len(labels))
face_recognizer = cv.face.LBPHFaceRecognizer_create()

features = np.array(features, dtype='object')
labels = np.array(labels)

# Features and Labels üzerinden eğitmek
face_recognizer.train(features, labels)

# Verilerin ve yüz tanıma sisteminin kaydı
face_recognizer.save('face_trained.yml')
np.save('features.npy', features)
np.save('labels.npy', labels)
print('------ Yüz tanıma sistemi başarıyla kaydedildi ------')