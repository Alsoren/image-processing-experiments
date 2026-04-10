import cv2 as cv
import numpy as np

img = cv.imread('Image Procress/images/city.jpg')
cv.imshow('city', img)

# Translation move x and y axis
def translation(img, x, y):
    transMat = np.float32([[1,0,x],[0,1,y]])        #-x --> left // x ve y gerektiğinde 0 ve 1 ile çarpılması için array
    dimesions = (img.shape[1], img.shape[0])        #-y --> up
    return cv.warpAffine(img, transMat, dimesions)  # öteleme formulü burda yapılır 

translated = translation(img, 100, 100)
cv.imshow('translated', translated)

# Rotation
def rotate(img, angle, rotPoint = None):
    (heigth, width) = img.shape[0:2]

    if rotPoint is None:
        rotPoint = (width//2, heigth//2)
    
    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimesions = (width, heigth)

    return cv.warpAffine(img, rotMat, dimesions)

rotated = rotate(img, 45)
cv.imshow('rotated', rotated)

# Flip
flipped = cv.flip(img, 0) # 0 --> dikey, 1 --> yatay, -1 --> bouth way
cv.imshow('flipped', flipped)

cv.waitKey(0)