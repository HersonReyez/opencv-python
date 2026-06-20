import cv2 as cv
import numpy as np
import os

###############################################
# Image Classifier Feature Detector with SIFT #
###############################################

## Import Images ##
path = 'Descriptores/ImagesQuery'
images = []
classNames = []
myList = os.listdir(path)
print('Total Classes Detected', len(myList))

for cl in myList:
    imgCur = cv.imread(f'{path}/{cl}',0)
    images.append(imgCur)
    classNames.append(os.path.splitext(cl)[0])
print(classNames)

## Key Points ##

# Initiate SIFT detector #
sift = cv.SIFT_create()

def findDes(images):
    desList = []
    for img in images:
        # find and compute the descriptors with SIFT #
        kp, des = sift.detectAndCompute(img, None)
        desList.append(des)
    return desList

desList = findDes(images)
print(len(desList))

## Matcher ##
def findID(img, desList, thres=15):
    kp2,des2 = sift.detectAndCompute(img,None)

    bf = cv.BFMatcher(cv.NORM_L2)

    matchList = []
    finalVal = -1
    try:
        for des in desList:
            matches = bf.knnMatch(des,des2,k=2)
            good = []
            for m,n in matches:
                if m.distance < 0.75*n.distance:
                    good.append([m])
            matchList.append(len(good))
    except:
        pass
    print(matchList)
    if len(matchList) != 0:
        maxMatches = max(matchList)
        if max(matchList) > thres:
            finalVal = matchList.index(maxMatches)
    return finalVal, maxMatches

# Capture video #

cap = cv.VideoCapture(0)

while True:
    succes, img2 = cap.read()
    imgOriginal = img2.copy()
    img2 = cv.cvtColor(img2, cv.COLOR_BGR2GRAY)

    id, matches = findID(img2, desList)
    if id != -1:
        text = f'{classNames[id]} | Coincidencias: {matches}'
        cv.putText(imgOriginal,text,(50,50),cv.FONT_HERSHEY_COMPLEX,1,(0,0,255),1)

    cv.imshow('img2', imgOriginal)
    if cv.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv.destroyAllWindows()