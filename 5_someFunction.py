import cv2 as cv

img = cv.imread('Image Procress/images/city.jpg')
cv.imshow('city', img)

# Converting to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

# Blur
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT) # (7,7) olsaydı blur artardı
cv.imshow('blur', blur)

# Edge Cascade
canny = cv.Canny(blur, 125, 175) # canny = cv.Canny(blur, 125, 175) çizgi sayısı azaltılmak isteniyorsa blurlu image kullanılır
cv.imshow('canny', canny)

# Dilating the image
dilated = cv.dilate(canny, (3,3), iterations=2)
cv.imshow('dilated', dilated)

# Eroding 
eroded = cv.erode(dilated, (3,3), iterations=2) # dilating edilirken girilen parametrelerin girilmesi durumunda cascade edilmiş haline döndürür
cv.imshow('eroded', eroded)

# Resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC) # orantısız bir şekilde yeninden boyutlandırma
cv.imshow('resize', resized) 

# Croping
cropped = img[50:200, 200:400]
cv.imshow('cropped', cropped)

cv.waitKey(0)