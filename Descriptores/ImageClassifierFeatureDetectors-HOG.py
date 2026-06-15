import cv2 as cv
import numpy as np
import os

###############################################
# Image Classifier using HOG descriptors       #
###############################################

## Import Images ##
path = 'Descriptores/ImagesQuery'
images = []
classNames = []
myList = os.listdir(path)

print('Total Classes Detected', len(myList))

for cl in myList:
    imgCur = cv.imread(f'{path}/{cl}')
    imgCur = cv.resize(imgCur, (128, 128))
    images.append(imgCur)
    classNames.append(os.path.splitext(cl)[0])

print(classNames)

## HOG Descriptor ##
hog = cv.HOGDescriptor()

def findDes(images):
    desList = []
    for img in images:
        gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
        des = hog.compute(gray)
        desList.append(des)
    return desList

desList = findDes(images)
print(len(desList))

## Comparación ##
def findID(img, desList, thres=0.5):
    img = cv.resize(img, (128, 128))
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

    des2 = hog.compute(gray)

    matchList = []
    finalVal = -1

    for des in desList:
        # distancia euclidiana
        dist = np.linalg.norm(des - des2)
        matchList.append(dist)

    print(matchList)

    # menor distancia = mejor match
    if len(matchList) != 0:
        minVal = min(matchList)
        if minVal < thres:
            finalVal = matchList.index(minVal)

    return finalVal

## Capture video ##
cap = cv.VideoCapture(0)

while True:
    success, img2 = cap.read()
    imgOriginal = img2.copy()

    id = findID(img2, desList)

    if id != -1:
        cv.putText(imgOriginal, classNames[id], (50,50),
                   cv.FONT_HERSHEY_COMPLEX, 1, (0,0,255), 1)

    cv.imshow('img2', imgOriginal)

    if cv.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv.destroyAllWindows()