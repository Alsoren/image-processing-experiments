import cv2 as cv

img = cv.imread('Image Procress/images/cat1.jpg')

if img is None:
    print("Resim bulunamadı!")
else:
    cv.imshow('Cat1', img)
    cv.waitKey(0)