import cv2
import numpy as np

image = cv2.imread('bloobs.jpg')
grayimage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    
params = cv2.SimpleBlobDetector_Params()
params.filterByArea = True
params.minArea = 100
params.filterByCircularity = True
params.minCircularity = 0.3
params.filterByConvexity = True
params.minConvexity = 0.2
params.filterByInertia = True
params.minInertiaRatio = 0.01
detector = cv2.SimpleBlobDetector_create(params)

keypoints = detector.detect(image)
blank = np.zeros((1,1))
blobs = cv2.drawKeypoints(image, keypoints, blank, (0,0,255),cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
totalblobs = len(keypoints)
text = 'number of circular blobs are ' + str(totalblobs)
cv2.putText(blobs, text, (20, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 2)
cv2.imshow('filtering circular blobs', blobs)
cv2.waitKey(0)