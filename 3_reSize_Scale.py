import cv2 as cv
def rescaleFrame(frame, scale= 0.75):
    width = int(frame.shape[1] * scale)
    heigth = int(frame.shape[0] * scale)
    dimensions = (width, heigth)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

# READ VİDEO

capture = cv.VideoCapture(r'Image Procress/Videos/video1.mp4')

if not capture.isOpened():
    raise FileNotFoundError("Video bulunamadı veya açılamadı!")

while True:
    isTrue, frame = capture.read()
    if not isTrue:
        break
    resize_frame = rescaleFrame(frame) # resized frame taken

    cv.imshow('Original Video', frame) 
    cv.imshow('Resized Video', resize_frame) # resized frame showed

    if cv.waitKey(20) & 0xFF == ord('d'):
        break

capture.release()
cv.destroyAllWindows()