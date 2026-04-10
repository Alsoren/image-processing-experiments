import cv2 as cv
import numpy as np

img = cv.imread('Image Procress/images/city.jpg')
cv.imshow('city', img)

canny = cv.Canny(img, 125, 175)
cv.imshow('canny', canny)

# TRESHOLD THE İMAGE
gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
ret, tresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow('tresh', tresh)

contours, hierarchies = cv.findContours(tresh, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)}, contour(s) found!')

# DRAW THE CONTOURS
blank = np.zeros(img.shape, dtype = 'uint8')
cv.drawContours(blank, contours, -1, (0,0,255), 1)
cv.imshow('Contours', blank)

cv.waitKey(0)