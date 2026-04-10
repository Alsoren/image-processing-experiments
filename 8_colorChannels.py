import cv2 as cv
import numpy as np

img = cv.imread('Image Procress/images/city.jpg')
cv.imshow('city', img)
blank = np.zeros(img.shape[:2], dtype='uint8')

b,g,r = cv.split(img)

# 3 Renk ayrımı beyaza yakın bölgede renk kullanımı az
cv.imshow('blue',b)
cv.imshow('green',g)
cv.imshow('red',r)

# 3 Renk ayrımı belirgin
blue = cv.merge([b,blank, blank])
green = cv.merge([blank, g, blank])
red = cv.merge([blank, blank, r])

cv.imshow('BLUE',blue)
cv.imshow('GREEN',green)
cv.imshow('RED',red)

cv.waitKey(0)