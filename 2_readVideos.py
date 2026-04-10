import cv2 as cv  # OpenCV'yi içe aktar

capture = cv.VideoCapture(r'Image Procress/Videos/video1.mp4')  # Video dosyasını aç

if not capture.isOpened():  # Video açılmadıysa hata ver
    raise FileNotFoundError("Video bulunamadı veya açılamadı!")

while True:  # Video bitene kadar kare kare oku
    isTrue, frame = capture.read()  # 1 frame oku
    if not isTrue:  # Frame okunmazsa (video bitti vb.) çık
        break

    cv.imshow('Video', frame)  # Frame'i ekranda göster

    # 20 ms bekler ve klavyeden basılan tuşu yakalar (FPS gibi bisi)
    if cv.waitKey(20) & 0xFF == ord('d'):  # 'd' basılırsa durdur
        break

capture.release()  # Video kaynağını kapat
cv.destroyAllWindows()  # Pencereleri kapat
