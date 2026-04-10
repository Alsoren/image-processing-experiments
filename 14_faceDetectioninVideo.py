import cv2 as cv  # OpenCV'yi içe aktar

capture = cv.VideoCapture(r'Image Procress/Videos/video2.mp4')  # Video dosyasını aç

if not capture.isOpened():  # Video açılmadıysa hata ver
    raise FileNotFoundError("Video bulunamadı veya açılamadı!")

haar_cascade = cv.CascadeClassifier('Image Procress/haar_face.xml')

while True:  # Video bitene kadar kare kare oku
    isTrue, frame = capture.read()  # 1 frame oku
    if not isTrue:  # Frame okunmazsa (video bitti vb.) çık
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(40, 40))
    
    for (x,y,w,h) in faces_rect:
        cv.rectangle(frame, (x,y), (x+w, y+h), (0,255,00), thickness=2)

    cv.imshow('Video', frame)  # Frame'i ekranda göster

    # 20 ms bekler ve klavyeden basılan tuşu yakalar (FPS gibi bisi)
    if cv.waitKey(20) & 0xFF == ord('d'):  # 'd' basılırsa durdur
        break

capture.release()  # Video kaynağını kapat
cv.destroyAllWindows()  # Pencereleri kapat