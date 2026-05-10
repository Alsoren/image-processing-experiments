================================================================================
  OpenCV Python Fundamentals
  
  Image & Video Processing with OpenCV
================================================================================
  Language    : Python
  Library     : OpenCV (cv2)
================================================================================
 
--------------------------------------------------------------------------------
ABOUT
--------------------------------------------------------------------------------
This repository contains hands-on Python scripts covering the fundamentals of
image and video processing using the OpenCV library. Each script focuses on a
single topic and is numbered in learning order — from basic image reading all
the way to face recognition.
 
--------------------------------------------------------------------------------
REQUIREMENTS
--------------------------------------------------------------------------------
  Python 3.x
  OpenCV   : pip install opencv-python
  NumPy    : pip install numpy
 
--------------------------------------------------------------------------------
SCRIPTS
--------------------------------------------------------------------------------
 
  1_readImage.py              Read and display an image
  2_readVideos.py             Read and display a video file or webcam feed
  3_reSize_Scale.py           Resize and scale images
  4_draw.py                   Draw shapes and text on images
  5_someFunction.py           Useful built-in OpenCV functions
  6_basicTransformations.py   Rotate, flip, and warp images
  7_konturlar.py              Find and draw contours
  8_colorChannels.py          Split and merge RGB/BGR color channels
  9_bitwiseOperators.py       Bitwise AND, OR, XOR, NOT operations
  10_histogram.py             Compute and plot image histograms
  11_tresholding.py           Binary, adaptive, and Otsu thresholding
  12_edgeDetection.py         Canny edge detection
  13_faceDetection.py         Detect faces in images using Haar cascades
  14_faceDetectioninVideo.py  Detect faces in real-time video
  15_face_recognition/        Face recognition (folder with full implementation)
 
--------------------------------------------------------------------------------
ASSETS
--------------------------------------------------------------------------------
  images/     Sample images used by the scripts
  Videos/     Sample video files used by the scripts
  haar_face.xml   Pre-trained Haar cascade model for face detection
 
--------------------------------------------------------------------------------
RUNNING
--------------------------------------------------------------------------------
Run any script directly:
 
  python 1_readImage.py
  python 13_faceDetection.py
 
Make sure the images/ and Videos/ folders are in the same directory as the
scripts, and that haar_face.xml is present for face detection scripts.
 
================================================================================
